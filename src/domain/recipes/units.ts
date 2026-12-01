import type { Dimension } from "@/domain/units";

/** Unités de saisie d'une recette (table public.units, même ordre). */
export const RECIPE_UNITS = [
  { code: "g", label: "g", dimension: "mass" },
  { code: "kg", label: "kg", dimension: "mass" },
  { code: "ml", label: "ml", dimension: "volume" },
  { code: "cl", label: "cl", dimension: "volume" },
  { code: "l", label: "l", dimension: "volume" },
  { code: "tsp", label: "c. à café", dimension: "volume" },
  { code: "tbsp", label: "c. à soupe", dimension: "volume" },
  { code: "piece", label: "pièce(s)", dimension: "count" },
] as const satisfies readonly { code: string; label: string; dimension: Dimension }[];

export type RecipeUnitCode = (typeof RECIPE_UNITS)[number]["code"];

export interface UnitConversions {
  defaultDimension: Dimension;
  densityGPerMl: number | null;
  pieceWeightG: number | null;
}

/**
 * Unités possibles pour un ingrédient : celles que le stock sait rapprocher de sa dimension
 * (même règle que le trigger recipe_ingredients_compute, migration 0008). Aucune conversion
 * devinée : sans densité, pas de volume pour un produit pesé ; sans poids unitaire, pas de
 * pièces.
 */
export function allowedUnits(ing: UnitConversions): (typeof RECIPE_UNITS)[number][] {
  const d = ing.defaultDimension;
  const density = ing.densityGPerMl !== null;
  const piece = ing.pieceWeightG !== null;
  const ok = (u: Dimension) =>
    u === d ||
    (u !== "count" && d !== "count" && density) ||
    (((u === "mass" && d === "count") || (u === "count" && d === "mass")) && piece) ||
    (((u === "volume" && d === "count") || (u === "count" && d === "volume")) && piece && density);
  return RECIPE_UNITS.filter((u) => ok(u.dimension));
}

/** Unité proposée par défaut à l'ajout d'un ingrédient. */
export function defaultUnit(ing: UnitConversions): RecipeUnitCode {
  return ing.defaultDimension === "count"
    ? "piece"
    : ing.defaultDimension === "volume"
      ? "ml"
      : "g";
}
