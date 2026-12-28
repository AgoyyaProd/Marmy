import "server-only";
import {
  extraCells,
  extraKindsOf,
  fitsBreakfastTaste,
  pickExtras,
  toExtras,
  type BreakfastTaste,
  type ExtraCell,
  type ExtraPick,
} from "@/domain/planning";
import { monthOf } from "@/domain/recipes/season";
import { addDays } from "@/lib/week";
import { toActionError } from "@/server/errors";
import type { createSupabaseServerClient } from "@/server/supabase/server";
import type { PlanningCatalog } from "./catalog";

type Db = Awaited<ReturnType<typeof createSupabaseServerClient>>;

/** Semaines de mémoire des cases : écartées pendant 4 semaines, moins de chances jusqu'à 8. */
const RECENT_WEEKS = 4;
const HISTORY_WEEKS = 8;
/** Écartés avec « Changer » : plus du tout proposés pendant un jour, moins pendant 4 semaines. */
const SKIP_HARD_MS = 86_400_000;
const SKIP_SOFT_MS = 28 * 86_400_000;

interface ExtrasMemory {
  recent: string[];
  history: Record<string, number>;
  skipped: string[];
  /** Écartés ces dernières heures : « Changer » ne ramène pas celui d'avant. */
  justSkipped: string[];
  /** Recette de chaque case déjà remplie de la semaine (« AAAA-MM-JJ:type »). */
  week: Map<string, string>;
}

/** Ce que le tirage des cases doit savoir : semaines passées, « Changer », semaine en cours. */
async function extrasMemory(db: Db, householdId: string, week: string): Promise<ExtrasMemory> {
  const now = Date.now();
  const [sides, skips] = await Promise.all([
    db
      .from("meal_plan_sides")
      .select("recipe_id, week_start, planned_on, kind")
      .eq("household_id", householdId)
      .not("kind", "is", null)
      .gte("week_start", addDays(week, -7 * HISTORY_WEEKS))
      .lte("week_start", week),
    db
      .from("recipe_skips")
      .select("recipe_id, skipped_at")
      .eq("household_id", householdId)
      .gte("skipped_at", new Date(now - SKIP_SOFT_MS).toISOString()),
  ]);
  if (sides.error) {
    throw new Error(`Lecture des petits-déj et desserts impossible : ${sides.error.message}`);
  }
  if (skips.error)
    throw new Error(`Lecture des recettes écartées impossible : ${skips.error.message}`);
  const history: Record<string, number> = {};
  const current = new Map<string, string>();
  for (const row of sides.data) {
    if (row.week_start === week) {
      if (row.planned_on && row.kind) current.set(`${row.planned_on}:${row.kind}`, row.recipe_id);
      continue;
    }
    const weeks = Math.round(
      (Date.parse(`${week}T00:00:00Z`) - Date.parse(`${row.week_start}T00:00:00Z`)) /
        (7 * 86_400_000),
    );
    history[row.recipe_id] = Math.min(history[row.recipe_id] ?? Infinity, weeks);
  }
  return {
    recent: Object.keys(history).filter((id) => history[id]! <= RECENT_WEEKS),
    history,
    skipped: [...new Set(skips.data.map((s) => s.recipe_id))],
    justSkipped: [
      ...new Set(
        skips.data
          .filter((s) => now - Date.parse(s.skipped_at) < SKIP_HARD_MS)
          .map((s) => s.recipe_id),
      ),
    ],
    week: current,
  };
}

async function write(
  db: Db,
  householdId: string,
  week: string,
  picks: readonly ExtraPick[],
  replaceWeek: boolean,
): Promise<void> {
  const { error } = await db.rpc("meal_extras_set", {
    p_household_id: householdId,
    p_week_start: week,
    p_rows: picks.map((p) => ({
      planned_on: p.day,
      kind: p.kind,
      recipe_id: p.recipeId,
      servings: p.servings,
    })),
    p_replace_week: replaceWeek,
  });
  if (error) throw toActionError(error);
}

interface Draw {
  catalog: Pick<PlanningCatalog, "extras" | "recipes" | "profile" | "packages">;
  people: number;
  seed: number;
  breakfastTaste: BreakfastTaste;
}

async function draw(
  db: Db,
  householdId: string,
  week: string,
  cells: readonly ExtraCell[],
  { catalog, people, seed, breakfastTaste }: Draw,
  excludeRecipeIds: readonly string[] = [],
): Promise<ExtraPick[]> {
  const memory = await extrasMemory(db, householdId, week);
  // Une seule case : pas une recette déjà dans une autre case de la semaine, ni une recette
  // écartée à l'instant (sinon « Changer » fait l'aller-retour entre deux recettes).
  const single = cells.length === 1 ? cells[0]! : null;
  const elsewhere = single
    ? [...memory.week]
        .filter(([cell]) => cell !== `${single.day}:${single.kind}`)
        .map(([, id]) => id)
    : [];
  return pickExtras({
    cells,
    pools: {
      breakfast: catalog.extras.breakfast.filter((c) =>
        fitsBreakfastTaste(catalog.recipes.get(c.id)?.tags ?? [], breakfastTaste),
      ),
      drink: catalog.extras.drink,
      dessert: catalog.extras.dessert,
    },
    people,
    baseServings: (id) => catalog.recipes.get(id)?.baseServings ?? people,
    seed,
    recentRecipeIds: memory.recent,
    history: memory.history,
    skippedRecipeIds: memory.skipped,
    excludeRecipeIds: [...excludeRecipeIds, ...elsewhere, ...(single ? memory.justSkipped : [])],
    profile: catalog.profile,
    month: monthOf(week),
    packages: catalog.packages,
  });
}

/**
 * Nouveau menu : petits-déj et desserts de la semaine type tirés à nouveau, à partir
 * d'aujourd'hui (un petit-déj d'hier ne sert plus à rien). Ce qui est déjà cuisiné reste.
 * Sans case cochée, rien ne change (les cases ajoutées à la main restent).
 */
export async function fillWeekExtras(
  db: Db,
  householdId: string,
  week: string,
  today: string,
  slots: readonly string[] | null,
  draw0: Draw,
): Promise<void> {
  const extras = toExtras(slots);
  if (!extras.size) return;
  const cells = extraCells(week, extras).filter((c) => c.day >= today);
  const picks = await draw(db, householdId, week, cells, draw0);
  await write(db, householdId, week, picks, true);
}

/** Une case : une recette au hasard (autre que `exclude` quand c'est possible). */
export async function fillExtraCell(
  db: Db,
  householdId: string,
  week: string,
  cell: ExtraCell,
  draw0: Draw,
  exclude: string | null,
): Promise<boolean> {
  const picks = await draw(db, householdId, week, [cell], draw0, exclude ? [exclude] : []);
  if (!picks.length) return false;
  await write(db, householdId, week, picks, false);
  if (exclude && exclude !== picks[0]!.recipeId) {
    // Mémoire du tirage : la recette écartée revient moins souvent ces prochaines semaines.
    // Sans conséquence si l'écriture échoue : la case est déjà remplie.
    await db.from("recipe_skips").insert({ household_id: householdId, recipe_id: exclude });
  }
  return true;
}

/** Une case : la recette choisie dans la recherche. Faux si elle n'est pas de ce type. */
export async function setExtraCell(
  db: Db,
  householdId: string,
  week: string,
  cell: ExtraCell,
  recipeId: string,
  people: number,
): Promise<boolean> {
  const { data, error } = await db
    .from("recipes")
    .select("tags, servings")
    .eq("id", recipeId)
    .eq("status", "published")
    .maybeSingle();
  if (error) throw toActionError(error);
  if (!data || !extraKindsOf(data.tags).includes(cell.kind)) return false;
  await write(
    db,
    householdId,
    week,
    [
      {
        ...cell,
        recipeId,
        servings: Math.max(1, Math.min(40, cell.kind === "dessert" ? data.servings : people)),
      },
    ],
    false,
  );
  return true;
}
