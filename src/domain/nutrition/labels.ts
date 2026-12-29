/**
 * Repères nutritionnels affichés sur les recettes (badges, filtre « Repas équilibré ») et
 * utilisés par le générateur de menus. Règles fixes, par portion, sur les valeurs Ciqual :
 * un plat au calcul non fiable (valeurs inconnues) n'a aucun repère.
 *
 * Les seuils d'un repas sont pris à environ un tiers des apports de référence d'un adulte.
 */

/** Plat riche : au-delà, c'est un « plat plaisir ». */
export const RICH_KCAL = 850;
export const RICH_SATURATED_FAT_G = 10;
/** Plat léger. */
export const LIGHT_MEAL_KCAL = 550;
export const LIGHT_MEAL_SATURATED_FAT_G = 7;
/** Riche en fibres. */
export const FIBER_RICH_G = 8;
/** Repas équilibré : énergie, graisses saturées, sel et fibres dans les repères. */
export const BALANCED = {
  minKcal: 400,
  maxKcal: 800,
  maxSaturatedFatG: 7,
  maxSaltG: 2,
  minFiberG: 6,
};

export interface ServingNutrition {
  kcal: number | null;
  saturatedFat: number | null;
  fiber: number | null;
  salt: number | null;
}

export function isRich(kcal: number | null, saturatedFatG: number | null): boolean {
  return (kcal ?? 0) > RICH_KCAL || (saturatedFatG ?? 0) > RICH_SATURATED_FAT_G;
}

export type NutritionBadge = "plaisir" | "leger" | "fibres";

export const NUTRITION_BADGE_LABEL: Record<NutritionBadge, string> = {
  plaisir: "Plat plaisir",
  leger: "Léger",
  fibres: "Riche en fibres",
};

export const NUTRITION_BADGE_RULE: Record<NutritionBadge, string> = {
  plaisir: `Plus de ${RICH_KCAL} kcal ou de ${RICH_SATURATED_FAT_G} g de graisses saturées par part`,
  leger: `${LIGHT_MEAL_KCAL} kcal au plus et ${LIGHT_MEAL_SATURATED_FAT_G} g de graisses saturées au plus par part`,
  fibres: `${FIBER_RICH_G} g de fibres ou plus par part`,
};

/**
 * Un seul repère par plat (repas uniquement), du plus marquant au moins marquant : plat
 * plaisir, puis léger, puis riche en fibres. null sans repère ou sans calcul fiable.
 */
export function nutritionBadge(n: ServingNutrition | null): NutritionBadge | null {
  if (!n || n.kcal === null) return null;
  if (isRich(n.kcal, n.saturatedFat)) return "plaisir";
  if (
    n.kcal <= LIGHT_MEAL_KCAL &&
    n.saturatedFat !== null &&
    n.saturatedFat <= LIGHT_MEAL_SATURATED_FAT_G
  ) {
    return "leger";
  }
  if (n.fiber !== null && n.fiber >= FIBER_RICH_G) return "fibres";
  return null;
}

/** Repas équilibré : les cinq repères tenus (une valeur inconnue ne passe pas). */
export function isBalancedMeal(n: ServingNutrition | null): boolean {
  if (!n || n.kcal === null || n.saturatedFat === null || n.salt === null || n.fiber === null) {
    return false;
  }
  return (
    n.kcal >= BALANCED.minKcal &&
    n.kcal <= BALANCED.maxKcal &&
    n.saturatedFat <= BALANCED.maxSaturatedFatG &&
    n.salt <= BALANCED.maxSaltG &&
    n.fiber >= BALANCED.minFiberG
  );
}
