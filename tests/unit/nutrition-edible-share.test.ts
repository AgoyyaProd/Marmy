import { describe, expect, it, vi } from "vitest";

vi.mock("server-only", () => ({}));

const { per100gFrom, perServing } = await import("@/server/modules/recipes/nutrition-data");

const cuisse = {
  kcal: 186,
  proteins_g: 17.2,
  carbs_g: 0,
  sugars_g: 0,
  fat_g: 13,
  saturated_fat_g: "3.5",
  fiber_g: 0,
  salt_g: null,
};

describe("part comestible (os, carcasse)", () => {
  it("garde les valeurs Ciqual telles quelles sans part comestible", () => {
    expect(per100gFrom(cuisse)?.kcal).toBe(186);
    expect(per100gFrom({ ...cuisse, edible_share: 1 })?.proteins).toBeCloseTo(17.2);
  });

  it("applique la part comestible à toutes les valeurs, sans inventer les manquantes", () => {
    const v = per100gFrom({ ...cuisse, edible_share: "0.73" });
    expect(v?.kcal).toBeCloseTo(135.78);
    expect(v?.saturatedFat).toBeCloseTo(2.555);
    expect(v?.salt).toBeNull();
  });

  it("ne compte pas l'os d'une cuisse de 250 g comme de la viande", () => {
    const line = (share: number) => ({
      quantity_base: 1000,
      dimension: "mass" as const,
      is_optional: false,
      ingredients: {
        name: "Cuisse de poulet",
        density_g_per_ml: null,
        piece_weight_g: 250,
        ingredient_nutrition: { ...cuisse, edible_share: share },
      },
    });
    expect(perServing([line(1)], 4)).toMatchObject({ kcal: 465, proteins: 43 });
    expect(perServing([line(0.73)], 4)).toMatchObject({ kcal: 339, proteins: 31 });
  });
});
