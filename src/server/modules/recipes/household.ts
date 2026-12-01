import "server-only";

import { allowedUnits, type RecipeUnitCode } from "@/domain/recipes/units";
import type { Dimension } from "@/domain/units";
import { getCurrentContext } from "@/server/modules/auth/session";
import { fetchAll } from "@/server/supabase/fetch-all";
import { createSupabaseServerClient } from "@/server/supabase/server";

/** Seau privé des photos de recettes du foyer (migration 0109). */
export const RECIPE_PHOTO_BUCKET = "recipe-photos";

/** Adresse d'affichage d'une photo de recette du foyer (servie par /photos/recettes/…). */
export function householdPhotoUrl(imagePath: string | null | undefined): string | null {
  return imagePath ? `/photos/recettes/${imagePath}` : null;
}

/** Types de plat proposés (étiquettes du catalogue, voir household_recipe_dish_tags). */
export const DISH_OPTIONS = [
  { value: "plat", label: "Plat" },
  { value: "salade", label: "Salade" },
  { value: "soupe", label: "Soupe" },
  { value: "dessert", label: "Dessert" },
  { value: "petit-dejeuner", label: "Petit-déjeuner" },
] as const;

/** Ingrédient proposé dans le formulaire, avec ses unités possibles. */
export interface RecipeIngredientOption {
  id: string;
  name: string;
  aliases: string[];
  units: { code: RecipeUnitCode; label: string }[];
  defaultUnit: RecipeUnitCode;
  /** Produit créé par le foyer (pas au catalogue commun). */
  own: boolean;
}

export interface RecipeFormLine {
  ingredientId: string;
  quantity: string;
  unit: RecipeUnitCode | "";
  optional: boolean;
  note: string;
}

export interface RecipeFormValues {
  id: string;
  title: string;
  description: string;
  dish: string;
  servings: number;
  prepMinutes: number;
  cookMinutes: number;
  restMinutes: number;
  imagePath: string | null;
  lines: RecipeFormLine[];
  steps: string[];
}

/** Ingrédients saisissables (commun + produits du foyer), avec leurs unités possibles. */
export async function getRecipeIngredientOptions(): Promise<RecipeIngredientOption[]> {
  const supabase = await createSupabaseServerClient();
  const [ingredients, aliases] = await Promise.all([
    fetchAll(
      (from, to) =>
        supabase
          .from("ingredients")
          .select("id, name, default_dimension, density_g_per_ml, piece_weight_g, household_id")
          .is("merged_into", null)
          .order("name")
          .order("id")
          .range(from, to),
      "des ingrédients",
    ),
    fetchAll(
      (from, to) =>
        supabase
          .from("ingredient_aliases")
          .select("alias_normalized, ingredient_id")
          .order("alias_normalized")
          .range(from, to),
      "des synonymes",
    ),
  ]);
  const byId = new Map<string, string[]>();
  for (const a of aliases) {
    const list = byId.get(a.ingredient_id);
    if (list) list.push(a.alias_normalized);
    else byId.set(a.ingredient_id, [a.alias_normalized]);
  }
  return ingredients.map((i) => {
    const conv = {
      defaultDimension: i.default_dimension as Dimension,
      densityGPerMl: i.density_g_per_ml === null ? null : Number(i.density_g_per_ml),
      pieceWeightG: i.piece_weight_g === null ? null : Number(i.piece_weight_g),
    };
    const units = allowedUnits(conv).map((u) => ({ code: u.code, label: u.label }));
    const preferred =
      conv.defaultDimension === "count" ? "piece" : conv.defaultDimension === "volume" ? "ml" : "g";
    return {
      id: i.id,
      name: i.name,
      aliases: byId.get(i.id) ?? [],
      units,
      defaultUnit: (units.some((u) => u.code === preferred)
        ? preferred
        : units[0]!.code) as RecipeUnitCode,
      own: i.household_id !== null,
    };
  });
}

/** Recette du foyer à modifier (null si absente, d'un autre foyer ou retirée). */
export async function getHouseholdRecipeForEdit(slug: string): Promise<RecipeFormValues | null> {
  const { household } = await getCurrentContext();
  if (!household) return null;
  const supabase = await createSupabaseServerClient();
  const { data, error } = await supabase
    .from("recipes")
    .select(
      "id, household_id, status, title, description, tags, servings, prep_minutes, cook_minutes, rest_minutes, image_path, recipe_ingredients (ingredient_id, quantity, unit_code, is_optional, preparation_note, position), recipe_steps (position, instruction)",
    )
    .eq("slug", slug)
    .maybeSingle();
  if (error) throw new Error(`Lecture de la recette impossible : ${error.message}`);
  if (!data || data.household_id !== household.id || data.status !== "published") return null;
  return {
    id: data.id,
    title: data.title,
    description: data.description ?? "",
    dish: data.tags.find((t) => DISH_OPTIONS.some((d) => d.value === t)) ?? "plat",
    servings: data.servings,
    prepMinutes: data.prep_minutes,
    cookMinutes: data.cook_minutes,
    restMinutes: data.rest_minutes,
    imagePath: data.image_path,
    lines: [...(data.recipe_ingredients ?? [])]
      .sort((a, b) => a.position - b.position)
      .map((l) => ({
        ingredientId: l.ingredient_id,
        quantity: l.quantity === null ? "" : String(Number(l.quantity)).replace(".", ","),
        unit: (l.unit_code ?? "") as RecipeUnitCode | "",
        optional: l.is_optional,
        note: l.preparation_note ?? "",
      })),
    steps: [...(data.recipe_steps ?? [])]
      .sort((a, b) => a.position - b.position)
      .map((s) => s.instruction),
  };
}
