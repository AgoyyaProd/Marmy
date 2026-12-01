import { describe, expect, it } from "vitest";
import { allowedUnits, defaultUnit } from "@/domain/recipes/units";

const codes = (i: Parameters<typeof allowedUnits>[0]) => allowedUnits(i).map((u) => u.code);

describe("allowedUnits", () => {
  it("riz (pesé, sans densité ni poids unitaire) : grammes seulement", () => {
    const riz = { defaultDimension: "mass", densityGPerMl: null, pieceWeightG: null } as const;
    expect(codes(riz)).toEqual(["g", "kg"]);
    expect(defaultUnit(riz)).toBe("g");
  });

  it("lait (volume, densité connue) : volumes et poids, pas de pièces", () => {
    expect(codes({ defaultDimension: "volume", densityGPerMl: 1.03, pieceWeightG: null })).toEqual([
      "g",
      "kg",
      "ml",
      "cl",
      "l",
      "tsp",
      "tbsp",
    ]);
  });

  it("œuf (pièce, poids connu) : pièces et poids", () => {
    const oeuf = { defaultDimension: "count", densityGPerMl: null, pieceWeightG: 50 } as const;
    expect(codes(oeuf)).toEqual(["g", "kg", "piece"]);
    expect(defaultUnit(oeuf)).toBe("piece");
  });

  it("pièce avec poids et densité : tout", () => {
    expect(codes({ defaultDimension: "count", densityGPerMl: 1, pieceWeightG: 100 })).toHaveLength(
      8,
    );
  });
});
