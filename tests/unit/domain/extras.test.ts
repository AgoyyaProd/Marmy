import { describe, expect, it } from "vitest";
import {
  extraCells,
  extraKindsOf,
  fitsBreakfastTaste,
  pickExtras,
  toExtras,
  type PlanCandidate,
} from "@/domain/planning";
import { toPattern } from "@/domain/planning";

function candidate(id: string): PlanCandidate {
  return {
    id,
    costPerServingMillicents: 100_000,
    missingPrices: 0,
    priorityUses: 0,
    stockCoverage: 0,
    varietyKeys: [],
  };
}

const WEEK = "2026-12-28";
const pools = {
  breakfast: ["pancakes", "porridge", "muffins"].map(candidate),
  drink: ["jus-pomme", "chocolat-chaud"].map(candidate),
  dessert: ["crumble", "mousse"].map(candidate),
};
const base = {
  pools,
  people: 2,
  baseServings: (id: string) => (id === "crumble" ? 6 : 4),
  seed: 3,
};

describe("petits-déjeuners et desserts", () => {
  it("lit les cases cochées sans toucher aux repas de la semaine type", () => {
    const slots = ["mon:dinner", "sat:breakfast", "sun:breakfast", "sun:dessert", "x:dessert"];
    expect([...toExtras(slots)]).toEqual(["sat:breakfast", "sun:breakfast", "sun:dessert"]);
    expect([...toPattern(slots).slots]).toEqual(["mon:dinner"]);
    expect(extraCells(WEEK, toExtras(slots))).toEqual([
      { day: "2027-01-02", kind: "breakfast" },
      { day: "2027-01-03", kind: "breakfast" },
      { day: "2027-01-03", kind: "dessert" },
    ]);
  });

  it("reconnaît le type d'une recette par ses tags", () => {
    expect(extraKindsOf(["petit-dejeuner", "dessert", "poele"])).toEqual(["breakfast", "dessert"]);
    expect(extraKindsOf(["boisson", "petit-dejeuner"])).toEqual(["breakfast", "drink"]);
    expect(extraKindsOf(["plat"])).toEqual([]);
  });

  it("une recette par case : parts du foyer au petit-déj, fournée entière en dessert", () => {
    const picks = pickExtras({
      ...base,
      cells: extraCells(WEEK, new Set(["sat:breakfast", "sun:breakfast", "sun:dessert"])),
    });
    expect(picks).toHaveLength(3);
    const breakfasts = picks.filter((p) => p.kind === "breakfast");
    expect(new Set(breakfasts.map((p) => p.recipeId)).size).toBe(2);
    expect(breakfasts.every((p) => p.servings === 2)).toBe(true);
    const dessert = picks.find((p) => p.kind === "dessert")!;
    expect(pools.dessert.map((c) => c.id)).toContain(dessert.recipeId);
    expect(dessert.servings).toBe(dessert.recipeId === "crumble" ? 6 : 4);
  });

  it("reprend une recette quand la liste est trop courte, et rien sans liste", () => {
    const cells = extraCells(WEEK, new Set(["mon:dessert", "tue:dessert", "wed:dessert"]));
    expect(pickExtras({ ...base, cells })).toHaveLength(3);
    expect(pickExtras({ ...base, cells, pools: { ...pools, dessert: [] } })).toEqual([]);
  });

  it("l'objectif de protéines des plats ne fait pas revenir les mêmes petits-déjeuners", () => {
    const pool = ["a", "b", "c", "d", "e"].map((id) => ({
      ...candidate(id),
      proteinPerServing: id === "a" ? 35 : 8,
    }));
    const cells = [{ day: "2027-01-02", kind: "breakfast" as const }];
    let a = 0;
    for (let seed = 0; seed < 400; seed++) {
      const [p] = pickExtras({
        ...base,
        seed,
        cells,
        pools: { ...pools, breakfast: pool },
        profile: { proteinTargetG: 30 },
      });
      if (p!.recipeId === "a") a++;
    }
    // Une chance sur cinq environ, et non plus de deux fois et demie plus que les autres.
    expect(a / 400).toBeLessThan(0.3);
  });

  it("un petit-déjeuner écarté avec « Changer » revient moins souvent", () => {
    const cells = [{ day: "2027-01-02", kind: "breakfast" as const }];
    let pancakes = 0;
    for (let seed = 0; seed < 300; seed++) {
      const [p] = pickExtras({ ...base, seed, cells, skippedRecipeIds: ["pancakes"] });
      if (p!.recipeId === "pancakes") pancakes++;
    }
    expect(pancakes / 300).toBeLessThan(0.25);
  });

  it("évite la recette qu'on change quand c'est possible", () => {
    const cells = [{ day: "2027-01-03", kind: "dessert" as const }];
    for (let seed = 0; seed < 20; seed++) {
      const [p] = pickExtras({ ...base, seed, cells, excludeRecipeIds: ["crumble"] });
      expect(p!.recipeId).toBe("mousse");
    }
  });

  it("même graine, même tirage", () => {
    const cells = extraCells(WEEK, new Set(["sat:breakfast", "sun:dessert"]));
    expect(pickExtras({ ...base, cells })).toEqual(pickExtras({ ...base, cells }));
  });

  it("petit-déj sucré, salé ou les deux : salé = tag « sale »", () => {
    expect(fitsBreakfastTaste(["petit-dejeuner", "sale"], "savory")).toBe(true);
    expect(fitsBreakfastTaste(["petit-dejeuner", "sale"], "sweet")).toBe(false);
    expect(fitsBreakfastTaste(["petit-dejeuner"], "sweet")).toBe(true);
    expect(fitsBreakfastTaste(["petit-dejeuner"], "savory")).toBe(false);
    expect(fitsBreakfastTaste(["petit-dejeuner"], "both")).toBe(true);
  });

  it("une boisson par personne, tirée parmi les boissons, rangée après le petit-déj", () => {
    const picks = pickExtras({
      ...base,
      cells: extraCells(WEEK, new Set(["sun:dessert", "sun:drink", "sun:breakfast"])),
    });
    expect(picks.map((p) => p.kind)).toEqual(["breakfast", "drink", "dessert"]);
    const drink = picks.find((p) => p.kind === "drink")!;
    expect(pools.drink.map((c) => c.id)).toContain(drink.recipeId);
    expect(drink.servings).toBe(2);
  });
});
