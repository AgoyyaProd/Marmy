import "server-only";
import { cacheLife, cacheTag } from "next/cache";
import { cache } from "react";
import { fetchAll } from "@/server/supabase/fetch-all";
import { createSupabasePublicClient } from "@/server/supabase/public";
import type { Supabase } from "@/server/modules/recipes/queries";
import { NUTRITION_COLUMNS, type NutritionRow } from "@/server/modules/recipes/nutrition-data";

/**
 * Catalogue de recettes lu par le générateur de menus et la page Recettes.
 *
 * Le catalogue commun (recettes publiées sans foyer, leurs ingrédients, leur nutrition, leurs
 * allergènes et régimes) ne change qu'à l'arrivée d'un lot : il est lu en anonyme et gardé
 * dans le cache partagé du serveur, pour ne pas relire un millier de recettes et leurs
 * dizaines de milliers de lignes à chaque page (la base saturait sous la charge). Les recettes
 * du foyer, elles, sont lues en direct à chaque fois.
 */

export type Dimension = "mass" | "volume" | "count";

export interface CatalogIngredient {
  slug: string;
  name: string;
  category: string;
  default_dimension: Dimension;
  density_g_per_ml: number | null;
  piece_weight_g: number | null;
  ingredient_nutrition: NutritionRow | null;
}

export interface CatalogLine {
  ingredient_id: string;
  is_optional: boolean;
  quantity_base: number | null;
  dimension: Dimension | null;
  ingredients: CatalogIngredient | null;
}

export interface CatalogRecipe {
  id: string;
  slug: string;
  title: string;
  description: string | null;
  household_id: string | null;
  image_path: string | null;
  servings: number;
  prep_minutes: number;
  rest_minutes: number;
  cook_minutes: number;
  tags: string[];
  /** Nombre d'étapes. */
  stepCount: number;
  recipe_ingredients: CatalogLine[];
  recipe_equipment: { equipment_code: string }[];
}

export interface CatalogData {
  /** Triées par identifiant (ordre stable du générateur). */
  recipes: CatalogRecipe[];
  allergens: { recipe_id: string; allergen_code: string }[];
  conflicts: { recipe_id: string; diet_code: string }[];
}

const RECIPE_COLUMNS = `id, slug, title, description, household_id, image_path, servings, prep_minutes, rest_minutes, cook_minutes, tags, recipe_ingredients (ingredient_id, is_optional, quantity_base, dimension, ingredients (slug, name, category, default_dimension, density_g_per_ml, piece_weight_g, ${NUTRITION_COLUMNS})), recipe_steps (count), recipe_equipment (equipment_code)`;

export interface RecipeRow {
  id: string;
  slug: string;
  title: string;
  description: string | null;
  household_id: string | null;
  image_path: string | null;
  servings: number;
  prep_minutes: number;
  rest_minutes: number;
  cook_minutes: number;
  tags: string[];
  recipe_ingredients:
    | {
        ingredient_id: string;
        is_optional: boolean;
        quantity_base: number | string | null;
        dimension: Dimension | null;
        ingredients: CatalogIngredient | null;
      }[]
    | null;
  recipe_steps: { count: number }[] | null;
  recipe_equipment: { equipment_code: string }[] | null;
}

function toRecipe(r: RecipeRow): CatalogRecipe {
  return {
    id: r.id,
    slug: r.slug,
    title: r.title,
    description: r.description,
    household_id: r.household_id,
    image_path: r.image_path,
    servings: r.servings,
    prep_minutes: r.prep_minutes,
    rest_minutes: r.rest_minutes,
    cook_minutes: r.cook_minutes,
    tags: r.tags,
    stepCount: r.recipe_steps?.[0]?.count ?? 0,
    recipe_ingredients: (r.recipe_ingredients ?? []).map((l) => ({
      ingredient_id: l.ingredient_id,
      is_optional: l.is_optional,
      quantity_base: l.quantity_base === null ? null : Number(l.quantity_base),
      dimension: l.dimension,
      ingredients: l.ingredients,
    })),
    recipe_equipment: r.recipe_equipment ?? [],
  };
}

const byId = (a: { id: string }, b: { id: string }) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0);

// --- Forme compacte gardée en cache ------------------------------------------------------------
// Chaque ingrédient n'y figure qu'une fois (les lignes le désignent par son rang) : l'entrée
// reste bien sous la taille maximale d'un élément du cache partagé.

/** [rang de l'ingrédient, facultatif (1/0), quantité de base, dimension] */
type PackedLine = [number, 0 | 1, number | null, Dimension | null];

interface PackedRecipe {
  id: string;
  slug: string;
  title: string;
  description: string | null;
  image_path: string | null;
  servings: number;
  prep: number;
  rest: number;
  cook: number;
  tags: string[];
  steps: number;
  equipment: string[];
  lines: PackedLine[];
}

export interface PackedCatalog {
  ingredientIds: string[];
  ingredients: (CatalogIngredient | null)[];
  recipes: PackedRecipe[];
  /** [rang de la recette, code] */
  allergens: [number, string][];
  conflicts: [number, string][];
}

/** Lit le catalogue commun en anonyme et le met en forme compacte. */
export async function readPublicCatalog(supabase: Supabase): Promise<PackedCatalog> {
  const [rows, allergenRows, conflictRows] = await Promise.all([
    fetchAll(
      (from, to) =>
        supabase
          .from("recipes")
          .select(RECIPE_COLUMNS)
          .is("household_id", null)
          .eq("status", "published")
          .order("id")
          .range(from, to),
      "du catalogue",
    ),
    fetchAll(
      (from, to) =>
        supabase
          .from("recipe_allergens")
          .select("recipe_id, allergen_code")
          .order("recipe_id")
          .order("allergen_code")
          .range(from, to),
      "des allergènes du catalogue",
    ),
    fetchAll(
      (from, to) =>
        supabase
          .from("recipe_diet_conflicts")
          .select("recipe_id, diet_code")
          .order("recipe_id")
          .order("diet_code")
          .range(from, to),
      "des régimes du catalogue",
    ),
  ]);

  return packCatalog(rows as unknown as RecipeRow[], allergenRows, conflictRows);
}

/** Met en forme compacte les lignes lues (fonction pure, exportée pour les tests). */
export function packCatalog(
  rows: RecipeRow[],
  allergenRows: { recipe_id: string | null; allergen_code: string | null }[],
  conflictRows: { recipe_id: string | null; diet_code: string | null }[],
): PackedCatalog {
  const ingredientRank = new Map<string, number>();
  const ingredientIds: string[] = [];
  const ingredients: (CatalogIngredient | null)[] = [];
  const recipeRank = new Map<string, number>();
  const recipes: PackedRecipe[] = rows.map((row, i) => {
    const r = toRecipe(row);
    recipeRank.set(r.id, i);
    return {
      id: r.id,
      slug: r.slug,
      title: r.title,
      description: r.description,
      image_path: r.image_path,
      servings: r.servings,
      prep: r.prep_minutes,
      rest: r.rest_minutes,
      cook: r.cook_minutes,
      tags: r.tags,
      steps: r.stepCount,
      equipment: r.recipe_equipment.map((e) => e.equipment_code),
      lines: r.recipe_ingredients.map((l) => {
        let rank = ingredientRank.get(l.ingredient_id);
        if (rank === undefined) {
          rank = ingredientIds.length;
          ingredientRank.set(l.ingredient_id, rank);
          ingredientIds.push(l.ingredient_id);
          ingredients.push(l.ingredients);
        }
        return [rank, l.is_optional ? 1 : 0, l.quantity_base, l.dimension];
      }),
    };
  });

  const pack = <K extends string>(rows: { recipe_id: string | null }[], key: K) =>
    rows.flatMap((row) => {
      const rank = row.recipe_id === null ? undefined : recipeRank.get(row.recipe_id);
      const code = (row as unknown as Record<K, string | null>)[key];
      return rank === undefined || !code ? [] : [[rank, code] as [number, string]];
    });

  return {
    ingredientIds,
    ingredients,
    recipes,
    allergens: pack(allergenRows, "allergen_code"),
    conflicts: pack(conflictRows, "diet_code"),
  };
}

/** Élément d'un tableau de la forme compacte ; un rang hors limites est une entrée corrompue. */
function at<T>(rows: readonly T[], rank: number): T {
  if (rank < 0 || rank >= rows.length) throw new Error("Catalogue en cache illisible.");
  return rows[rank] as T;
}

/** Remet la forme compacte sous la forme lue par les modules (exportée pour les tests). */
export function unpackCatalog(packed: PackedCatalog): CatalogData {
  const recipes: CatalogRecipe[] = packed.recipes.map((r) => ({
    id: r.id,
    slug: r.slug,
    title: r.title,
    description: r.description,
    household_id: null,
    image_path: r.image_path,
    servings: r.servings,
    prep_minutes: r.prep,
    rest_minutes: r.rest,
    cook_minutes: r.cook,
    tags: r.tags,
    stepCount: r.steps,
    recipe_ingredients: r.lines.map(([rank, optional, quantity, dimension]) => ({
      ingredient_id: at(packed.ingredientIds, rank),
      is_optional: optional === 1,
      quantity_base: quantity,
      dimension,
      ingredients: at(packed.ingredients, rank),
    })),
    recipe_equipment: r.equipment.map((equipment_code) => ({ equipment_code })),
  }));
  return {
    recipes,
    allergens: packed.allergens.map(([rank, allergen_code]) => ({
      recipe_id: at(packed.recipes, rank).id,
      allergen_code,
    })),
    conflicts: packed.conflicts.map(([rank, diet_code]) => ({
      recipe_id: at(packed.recipes, rank).id,
      diet_code,
    })),
  };
}

/**
 * Catalogue commun, gardé une heure dans le cache partagé de l'hébergeur (une nouvelle mise
 * en ligne repart de zéro). Lecture anonyme : rien du foyer n'entre dans le cache.
 */
async function cachedPublicCatalog(): Promise<PackedCatalog> {
  "use cache: remote";
  cacheLife("hours");
  cacheTag("catalogue");
  return readPublicCatalog(createSupabasePublicClient() as unknown as Supabase);
}

/** Catalogue commun déballé, une fois par requête. */
const publicCatalog = cache(async () => unpackCatalog(await cachedPublicCatalog()));

/** Recettes publiées du foyer, lues en direct avec leurs allergènes et régimes. */
async function householdCatalog(supabase: Supabase, householdId: string): Promise<CatalogData> {
  const rows = await fetchAll(
    (from, to) =>
      supabase
        .from("recipes")
        .select(RECIPE_COLUMNS)
        .eq("household_id", householdId)
        .eq("status", "published")
        .order("id")
        .range(from, to),
    "des recettes du foyer",
  );
  const recipes = (rows as unknown as RecipeRow[]).map(toRecipe);
  if (recipes.length === 0) return { recipes, allergens: [], conflicts: [] };
  const ids = recipes.map((r) => r.id);
  const [allergens, conflicts] = await Promise.all([
    fetchAll(
      (from, to) =>
        supabase
          .from("recipe_allergens")
          .select("recipe_id, allergen_code")
          .in("recipe_id", ids)
          .order("recipe_id")
          .order("allergen_code")
          .range(from, to),
      "des allergènes du foyer",
    ),
    fetchAll(
      (from, to) =>
        supabase
          .from("recipe_diet_conflicts")
          .select("recipe_id, diet_code")
          .in("recipe_id", ids)
          .order("recipe_id")
          .order("diet_code")
          .range(from, to),
      "des régimes du foyer",
    ),
  ]);
  const clean = <T extends { recipe_id: string | null }>(rows: T[], key: keyof T) =>
    rows.filter((row) => row.recipe_id !== null && row[key] !== null);
  return {
    recipes,
    allergens: clean(allergens, "allergen_code") as CatalogData["allergens"],
    conflicts: clean(conflicts, "diet_code") as CatalogData["conflicts"],
  };
}

/**
 * Recettes publiées visibles par le foyer : le catalogue commun (en cache) et les siennes (en
 * direct). Sans foyer (visiteur), le catalogue commun seul.
 */
export async function loadCatalog(
  supabase: Supabase,
  householdId: string | null,
): Promise<CatalogData> {
  const [common, own] = await Promise.all([
    publicCatalog(),
    householdId ? householdCatalog(supabase, householdId) : null,
  ]);
  if (!own || own.recipes.length === 0) return common;
  return {
    recipes: [...common.recipes, ...own.recipes].sort(byId),
    allergens: [...common.allergens, ...own.allergens],
    conflicts: [...common.conflicts, ...own.conflicts],
  };
}
