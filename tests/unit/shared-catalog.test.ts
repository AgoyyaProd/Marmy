import { describe, expect, it, vi } from "vitest";

vi.mock("server-only", () => ({}));
vi.mock("next/cache", () => ({ cacheLife: () => {}, cacheTag: () => {} }));

const { packCatalog, unpackCatalog } = await import("@/server/modules/recipes/shared-catalog");
type Row = Parameters<typeof packCatalog>[0][number];

const nutrition = {
  kcal: 52,
  proteins_g: 0.3,
  carbs_g: 11,
  sugars_g: 10,
  fat_g: 0.2,
  saturated_fat_g: 0,
  fiber_g: 2,
  salt_g: 0,
};
const pomme = {
  slug: "pomme",
  name: "Pomme",
  category: "fruits",
  default_dimension: "count" as const,
  density_g_per_ml: null,
  piece_weight_g: 150,
  ingredient_nutrition: nutrition,
};
const sucre = {
  slug: "sucre",
  name: "Sucre",
  category: "epicerie_sucree",
  default_dimension: "mass" as const,
  density_g_per_ml: 0.85,
  piece_weight_g: null,
  ingredient_nutrition: null,
};

function row(id: string, lines: Row["recipe_ingredients"], extra: Partial<Row> = {}): Row {
  return {
    id,
    slug: `recette-${id}`,
    title: `Recette ${id}`,
    description: "Une description",
    household_id: null,
    image_path: null,
    servings: 4,
    prep_minutes: 10,
    rest_minutes: 0,
    cook_minutes: 20,
    tags: ["dessert", "four"],
    recipe_ingredients: lines,
    recipe_steps: [{ count: 5 }],
    recipe_equipment: [{ equipment_code: "four" }],
    ...extra,
  };
}

describe("catalogue commun en cache", () => {
  const rows: Row[] = [
    row("a", [
      {
        ingredient_id: "i-pomme",
        is_optional: false,
        quantity_base: 6,
        dimension: "count",
        ingredients: pomme,
      },
      {
        ingredient_id: "i-sucre",
        is_optional: true,
        quantity_base: "80.000",
        dimension: "mass",
        ingredients: sucre,
      },
    ]),
    row(
      "b",
      [
        {
          ingredient_id: "i-pomme",
          is_optional: false,
          quantity_base: null,
          dimension: null,
          ingredients: pomme,
        },
      ],
      { recipe_steps: null, recipe_equipment: null, image_path: "photo.jpg" },
    ),
  ];
  const allergens = [
    { recipe_id: "a", allergen_code: "lait" },
    { recipe_id: "inconnue", allergen_code: "gluten" },
    { recipe_id: null, allergen_code: "oeuf" },
  ];
  const conflicts = [
    { recipe_id: "b", diet_code: "vegan" },
    { recipe_id: "b", diet_code: null },
  ];

  it("garde chaque ingrédient une seule fois dans la forme compacte", () => {
    const packed = packCatalog(rows, allergens, conflicts);
    expect(packed.ingredientIds).toEqual(["i-pomme", "i-sucre"]);
    expect(packed.ingredients).toEqual([pomme, sucre]);
    expect(packed.recipes[1]?.lines).toEqual([[0, 0, null, null]]);
  });

  it("rend à l'identique recettes, lignes, allergènes et régimes", () => {
    const data = unpackCatalog(packCatalog(rows, allergens, conflicts));
    expect(data.recipes).toEqual([
      {
        id: "a",
        slug: "recette-a",
        title: "Recette a",
        description: "Une description",
        household_id: null,
        image_path: null,
        servings: 4,
        prep_minutes: 10,
        rest_minutes: 0,
        cook_minutes: 20,
        tags: ["dessert", "four"],
        stepCount: 5,
        recipe_ingredients: [
          {
            ingredient_id: "i-pomme",
            is_optional: false,
            quantity_base: 6,
            dimension: "count",
            ingredients: pomme,
          },
          {
            ingredient_id: "i-sucre",
            is_optional: true,
            quantity_base: 80,
            dimension: "mass",
            ingredients: sucre,
          },
        ],
        recipe_equipment: [{ equipment_code: "four" }],
      },
      {
        id: "b",
        slug: "recette-b",
        title: "Recette b",
        description: "Une description",
        household_id: null,
        image_path: "photo.jpg",
        servings: 4,
        prep_minutes: 10,
        rest_minutes: 0,
        cook_minutes: 20,
        tags: ["dessert", "four"],
        stepCount: 0,
        recipe_ingredients: [
          {
            ingredient_id: "i-pomme",
            is_optional: false,
            quantity_base: null,
            dimension: null,
            ingredients: pomme,
          },
        ],
        recipe_equipment: [],
      },
    ]);
    // Les lignes d'une recette absente du catalogue ou incomplètes sont écartées.
    expect(data.allergens).toEqual([{ recipe_id: "a", allergen_code: "lait" }]);
    expect(data.conflicts).toEqual([{ recipe_id: "b", diet_code: "vegan" }]);
  });

  it("refuse une entrée de cache corrompue plutôt que de rendre des lignes vides", () => {
    const packed = packCatalog(rows, [], []);
    packed.recipes[0]?.lines.push([9, 0, 1, "count"]);
    expect(() => unpackCatalog(packed)).toThrow("Catalogue en cache illisible.");
  });
});
