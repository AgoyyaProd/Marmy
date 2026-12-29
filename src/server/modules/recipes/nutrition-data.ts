import "server-only";
import {
  computeRecipeNutrition,
  portionProfile,
  weekBalance,
  type Per100g,
  type WeekBalance,
} from "@/domain/nutrition";
import { fromBase } from "@/domain/units";
import type { Supabase } from "@/server/modules/recipes/queries";

/** Colonnes nutritionnelles d'un ingrédient (table Ciqual reliée). */
export const NUTRITION_COLUMNS =
  "ingredient_nutrition (kcal, proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, edible_share)";

type NumLike = number | string | null;
export interface NutritionRow {
  kcal: NumLike;
  proteins_g: NumLike;
  carbs_g: NumLike;
  sugars_g: NumLike;
  fat_g: NumLike;
  saturated_fat_g: NumLike;
  fiber_g: NumLike;
  salt_g: NumLike;
  /** Part comestible du poids acheté (os, carcasse) ; absente = 1. */
  edible_share?: NumLike;
}

/**
 * Valeurs pour 100 g ACHETÉS d'une ligne Ciqual, NULL conservés (jamais devinés). Ciqual
 * donne la partie comestible : pour un morceau pesé avec l'os, les valeurs sont multipliées
 * par sa part comestible (0167), pour que l'os ne compte pas comme de la viande.
 */
export function per100gFrom(n: NutritionRow | null): Per100g | null {
  if (!n) return null;
  const share =
    n.edible_share === undefined || n.edible_share === null ? 1 : Number(n.edible_share);
  const v = (x: NumLike): number | null => (x === null ? null : Number(x) * share);
  return {
    kcal: v(n.kcal),
    proteins: v(n.proteins_g),
    carbs: v(n.carbs_g),
    sugars: v(n.sugars_g),
    fat: v(n.fat_g),
    saturatedFat: v(n.saturated_fat_g),
    fiber: v(n.fiber_g),
    salt: v(n.salt_g),
  };
}

/**
 * Équilibre d'un menu : une entrée par repas planifié (une même recette deux fois compte
 * deux repas). Les valeurs sont celles d'une portion de chaque recette.
 */
export async function loadWeekBalance(
  supabase: Supabase,
  meals: readonly { recipeId: string; title: string }[],
): Promise<WeekBalance | null> {
  if (meals.length === 0) return null;
  const ids = [...new Set(meals.map((m) => m.recipeId))];
  const { data, error } = await supabase
    .from("recipes")
    .select(
      `id, servings, recipe_ingredients (quantity_base, dimension, is_optional, ingredients (slug, name, category, density_g_per_ml, piece_weight_g, ${NUTRITION_COLUMNS}))`,
    )
    .in("id", ids);
  if (error) throw new Error(`Lecture des recettes du menu impossible : ${error.message}`);

  const byId = new Map(
    (data ?? []).map((r) => {
      const lines = (r.recipe_ingredients ?? []).map((l) => ({
        slug: l.ingredients?.slug ?? "",
        category: l.ingredients?.category ?? "",
        name: l.ingredients?.name ?? "?",
        optional: l.is_optional,
        quantity:
          l.quantity_base !== null && l.dimension
            ? fromBase(String(l.quantity_base), l.dimension)
            : null,
        conversions: {
          densityGPerMl: l.ingredients?.density_g_per_ml ?? null,
          pieceWeightG: l.ingredients?.piece_weight_g ?? null,
        },
        per100g: per100gFrom(l.ingredients?.ingredient_nutrition ?? null),
      }));
      return [
        r.id,
        {
          nutrition: computeRecipeNutrition(lines, r.servings),
          profile: portionProfile(lines, r.servings),
        },
      ] as const;
    }),
  );

  return weekBalance(
    meals.flatMap((m) => {
      const r = byId.get(m.recipeId);
      return r ? [{ title: m.title, ...r }] : [];
    }),
  );
}

/** Ligne de recette telle que lue avec NUTRITION_COLUMNS (catalogue, menu, recettes). */
export interface ProteinLine {
  quantity_base: number | string | null;
  dimension: "mass" | "volume" | "count" | null;
  is_optional: boolean;
  ingredients: {
    name: string;
    density_g_per_ml: number | null;
    piece_weight_g: number | null;
    ingredient_nutrition: NutritionRow | null;
  } | null;
}

/**
 * Protéines d'une portion (table Ciqual), arrondies au gramme ; null si le calcul n'est pas
 * fiable (trop d'ingrédients sans valeur ou sans conversion en grammes).
 */
export function proteinPerServing(lines: readonly ProteinLine[], servings: number): number | null {
  return perServing(lines, servings)?.proteins ?? null;
}

/**
 * Calories, protéines, graisses saturées, fibres et sel d'une portion (table Ciqual) ; null si le
 * calcul n'est pas fiable. Les trois derniers sont null quand une valeur manque (total partiel).
 */
export function perServing(
  lines: readonly ProteinLine[],
  servings: number,
): {
  kcal: number;
  proteins: number;
  saturatedFat: number | null;
  fiber: number | null;
  salt: number | null;
} | null {
  const nutrition = computeRecipeNutrition(
    lines.map((l) => ({
      name: l.ingredients?.name ?? "?",
      optional: l.is_optional,
      quantity:
        l.quantity_base !== null && l.dimension
          ? fromBase(String(l.quantity_base), l.dimension)
          : null,
      conversions: {
        densityGPerMl: l.ingredients?.density_g_per_ml ?? null,
        pieceWeightG: l.ingredients?.piece_weight_g ?? null,
      },
      per100g: per100gFrom(l.ingredients?.ingredient_nutrition ?? null),
    })),
    servings,
  );
  if (!nutrition?.reliable) return null;
  const { saturatedFat, fiber, salt } = nutrition.perServing;
  return {
    kcal: Math.round(nutrition.perServing.kcal.value),
    proteins: Math.round(nutrition.perServing.proteins.value),
    saturatedFat: saturatedFat.partial ? null : Math.round(saturatedFat.value * 10) / 10,
    fiber: fiber.partial ? null : Math.round(fiber.value * 10) / 10,
    salt: salt.partial ? null : Math.round(salt.value * 10) / 10,
  };
}
