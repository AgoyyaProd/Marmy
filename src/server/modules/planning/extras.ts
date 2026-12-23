import "server-only";
import {
  extraCells,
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

/** Recettes des cases petit-déj et dessert des 4 semaines précédentes. */
async function recentExtras(db: Db, householdId: string, week: string): Promise<string[]> {
  const { data, error } = await db
    .from("meal_plan_sides")
    .select("recipe_id")
    .eq("household_id", householdId)
    .not("kind", "is", null)
    .gte("week_start", addDays(week, -28))
    .lt("week_start", week);
  if (error) throw new Error(`Lecture des petits-déj et desserts impossible : ${error.message}`);
  return [...new Set(data.map((r) => r.recipe_id))];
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
    recentRecipeIds: await recentExtras(db, householdId, week),
    excludeRecipeIds,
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
  return true;
}
