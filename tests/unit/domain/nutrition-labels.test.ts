import { describe, expect, it } from "vitest";
import { isBalancedMeal, nutritionBadge } from "@/domain/nutrition/labels";

const n = (kcal: number | null, saturatedFat: number | null, fiber: number | null, salt = 1.2) => ({
  kcal,
  saturatedFat,
  fiber,
  salt,
});

describe("repères nutritionnels des repas", () => {
  it("plat plaisir au-delà de 850 kcal ou de 10 g de graisses saturées", () => {
    expect(nutritionBadge(n(900, 5, 9))).toBe("plaisir");
    expect(nutritionBadge(n(600, 12, 9))).toBe("plaisir");
  });

  it("léger : 550 kcal et 7 g de graisses saturées au plus, avant riche en fibres", () => {
    expect(nutritionBadge(n(500, 4, 10))).toBe("leger");
    expect(nutritionBadge(n(500, null, 10))).toBe("fibres");
    expect(nutritionBadge(n(650, 6, 8))).toBe("fibres");
    expect(nutritionBadge(n(650, 6, 5))).toBeNull();
  });

  it("aucun repère sans calcul fiable", () => {
    expect(nutritionBadge(null)).toBeNull();
    expect(nutritionBadge(n(null, 2, 10))).toBeNull();
  });

  it("repas équilibré : les cinq repères tenus, une valeur inconnue ne passe pas", () => {
    expect(isBalancedMeal(n(620, 5, 7))).toBe(true);
    expect(isBalancedMeal(n(620, 5, 7, 2.5))).toBe(false);
    expect(isBalancedMeal(n(350, 5, 7))).toBe(false);
    expect(isBalancedMeal(n(620, 8, 7))).toBe(false);
    expect(isBalancedMeal(n(620, 5, 4))).toBe(false);
    expect(isBalancedMeal(n(620, 5, null))).toBe(false);
  });
});
