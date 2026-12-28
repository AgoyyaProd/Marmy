import { generatePlan, type PlanCandidate, type PlanRequest } from "./generate";
import { weekDays, WEEKDAY_CODES, type WeekdayCode } from "./schedule";

/**
 * Petits-déjeuners et desserts : en plus des repas, cochés jour par jour dans la semaine type
 * (« sat:breakfast », « sun:dessert »). Ce ne sont pas des repas : ni dans le nombre de repas,
 * ni dans les restes. Au menu, une case (jour, type) reçoit une recette « à côté ».
 */

export type ExtraKind = "breakfast" | "drink" | "dessert";
/** Ordre d'affichage : petit-déj, boisson, puis dessert. */
export const EXTRA_KINDS: readonly ExtraKind[] = ["breakfast", "drink", "dessert"];
export type ExtraSlot = `${WeekdayCode}:${ExtraKind}`;

export const ALL_EXTRA_SLOTS: readonly ExtraSlot[] = EXTRA_KINDS.flatMap((k) =>
  WEEKDAY_CODES.map((d) => `${d}:${k}` as const),
);

export const EXTRA_PRESETS = {
  petit_dej_week_end: ["sat:breakfast", "sun:breakfast"],
  dessert_dimanche: ["sun:dessert"],
  boisson_matin: [
    "mon:drink",
    "tue:drink",
    "wed:drink",
    "thu:drink",
    "fri:drink",
    "sat:drink",
    "sun:drink",
  ],
} as const satisfies Record<string, readonly ExtraSlot[]>;

export const EXTRA_LABEL: Record<ExtraKind, string> = {
  breakfast: "Petit-déj",
  drink: "Boisson",
  dessert: "Dessert",
};

export function isExtraSlot(value: string): value is ExtraSlot {
  return (ALL_EXTRA_SLOTS as readonly string[]).includes(value);
}

/** Les cases petit-déj et dessert cochées dans la semaine type stockée. */
export function toExtras(slots: readonly string[] | null | undefined): Set<ExtraSlot> {
  return new Set((slots ?? []).filter(isExtraSlot));
}

/** Une case datée : un jour de la semaine et un type. */
export interface ExtraCell {
  day: string;
  kind: ExtraKind;
}

/** Les cases cochées de la semaine (lundi `weekStart`), jour par jour, petit-déj d'abord. */
export function extraCells(weekStart: string, extras: ReadonlySet<string>): ExtraCell[] {
  return weekDays(weekStart).flatMap((day, i) =>
    EXTRA_KINDS.filter((k) => extras.has(`${WEEKDAY_CODES[i]!}:${k}`)).map((kind) => ({
      day,
      kind,
    })),
  );
}

/** Le type d'une recette pour ces cases : tag « petit-dejeuner », « boisson » ou « dessert ». */
export function extraKindsOf(tags: readonly string[]): ExtraKind[] {
  return [
    ...(tags.includes("petit-dejeuner") ? (["breakfast"] as const) : []),
    ...(tags.includes("boisson") ? (["drink"] as const) : []),
    ...(tags.includes("dessert") ? (["dessert"] as const) : []),
  ];
}

export interface ExtraPickRequest {
  cells: readonly ExtraCell[];
  pools: Record<ExtraKind, readonly PlanCandidate[]>;
  /** Parts d'un petit-déjeuner ou d'une boisson : une par personne du foyer. */
  people: number;
  /** Parts de la recette telle qu'écrite : un dessert est une fournée pour le foyer. */
  baseServings: (recipeId: string) => number;
  seed: number;
  /** Recettes de ces cases ces 4 dernières semaines : écartées tant qu'il reste d'autres choix. */
  recentRecipeIds?: readonly string[];
  /** Semaines écoulées depuis la dernière fois en case (1 à 8) : moins de chances. */
  history?: Readonly<Record<string, number>>;
  /** Écartées récemment avec « Changer » : moins de chances. */
  skippedRecipeIds?: readonly string[];
  /** Recettes à éviter (celle qu'on change, celles déjà dans la semaine). */
  excludeRecipeIds?: readonly string[];
  profile?: PlanRequest["profile"];
  month?: number;
  packages?: PlanRequest["packages"];
}

export interface ExtraPick extends ExtraCell {
  recipeId: string;
  servings: number;
}

/**
 * Tire une recette par case, comme les plats (mêmes poids : garde-manger, favoris, saison,
 * variété, mémoire), chaque type dans sa liste. Pas deux fois la même recette dans la semaine
 * tant que la liste suffit ; ensuite on reprend depuis le début. Déterministe pour une graine.
 * L'objectif de protéines par part vaut pour les plats : il ne pèse pas ici, sinon les
 * quelques petits-déjeuners très protéinés revenaient toutes les semaines.
 */
export function pickExtras(req: ExtraPickRequest): ExtraPick[] {
  const out: ExtraPick[] = [];
  const used = new Set<string>(req.excludeRecipeIds ?? []);
  EXTRA_KINDS.forEach((kind, k) => {
    const cells = req.cells.filter((c) => c.kind === kind);
    if (!cells.length) return;
    const pool = req.pools[kind].filter((c) => !used.has(c.id));
    const fallback = pool.length ? pool : req.pools[kind];
    if (!fallback.length) return;
    const drawn = generatePlan(fallback, {
      mealCount: Math.min(21, cells.length),
      people: Math.max(1, Math.min(20, req.people)),
      budgetCents: null,
      locked: [],
      recentRecipeIds: req.recentRecipeIds,
      history: req.history,
      skippedRecipeIds: req.skippedRecipeIds,
      profile: req.profile ? { ...req.profile, proteinTargetG: null } : undefined,
      month: req.month,
      packages: req.packages,
      seed: (req.seed + k * 7919) % 2 ** 30,
    }).entries.map((e) => e.recipeId);
    if (!drawn.length) return;
    cells.forEach((cell, i) => {
      const recipeId = drawn[i % drawn.length]!;
      used.add(recipeId);
      out.push({
        ...cell,
        recipeId,
        servings:
          kind === "dessert"
            ? Math.max(1, Math.min(40, req.baseServings(recipeId)))
            : Math.max(1, Math.min(40, req.people)),
      });
    });
  });
  return out.sort((a, b) =>
    a.day === b.day
      ? EXTRA_KINDS.indexOf(a.kind) - EXTRA_KINDS.indexOf(b.kind)
      : a.day < b.day
        ? -1
        : 1,
  );
}

/** Petit-déjeuner préféré du foyer : sucré, salé ou les deux. */
export type BreakfastTaste = "both" | "sweet" | "savory";
export const BREAKFAST_TASTES: readonly BreakfastTaste[] = ["both", "sweet", "savory"];

export function isBreakfastTaste(value: unknown): value is BreakfastTaste {
  return (BREAKFAST_TASTES as readonly unknown[]).includes(value);
}

/** Un petit-déjeuner est salé s'il porte le tag « sale », sucré sinon. */
export function fitsBreakfastTaste(tags: readonly string[], taste: BreakfastTaste): boolean {
  if (taste === "both") return true;
  return tags.includes("sale") === (taste === "savory");
}
