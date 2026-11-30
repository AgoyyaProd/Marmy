import { describe, expect, it } from "vitest";
import { siblingLots, withSiblings } from "@/domain/shopping";

const familyOf = new Map([
  ["spaghetti", "pates"],
  ["penne", "pates"],
  ["farfalle", "pates"],
  ["basmati", "riz"],
  ["thai", "riz"],
]);

describe("familles interchangeables", () => {
  it("des penne en stock servent une recette qui demande des spaghetti", () => {
    const out = siblingLots(
      [{ id: "l1", ingredientId: "penne" }],
      familyOf,
      new Set(["spaghetti"]),
    );
    expect(out).toEqual([{ id: "l1", ingredientId: "spaghetti" }]);
  });

  it("une variante demandée garde ses lots", () => {
    const out = siblingLots(
      [{ id: "l1", ingredientId: "penne" }],
      familyOf,
      new Set(["spaghetti", "penne"]),
    );
    expect(out[0]!.ingredientId).toBe("penne");
  });

  it("le parent demandé est laissé aux variantes classiques", () => {
    const out = siblingLots(
      [{ id: "l1", ingredientId: "penne" }],
      familyOf,
      new Set(["spaghetti", "pates"]),
    );
    expect(out[0]!.ingredientId).toBe("penne");
  });

  it("pas de passage d'une famille à l'autre, ni hors famille", () => {
    const out = siblingLots(
      [
        { id: "l1", ingredientId: "basmati" },
        { id: "l2", ingredientId: "farine" },
      ],
      familyOf,
      new Set(["spaghetti"]),
    );
    expect(out.map((l) => l.ingredientId)).toEqual(["basmati", "farine"]);
  });

  it("plusieurs sœurs demandées : attribution déterministe", () => {
    const out = siblingLots(
      [{ id: "l1", ingredientId: "farfalle" }],
      familyOf,
      new Set(["spaghetti", "penne"]),
    );
    expect(out[0]!.ingredientId).toBe("penne");
  });

  it("présence : une variante présente rend toutes ses sœurs disponibles", () => {
    expect([...withSiblings(["thai", "farine"], familyOf)].sort()).toEqual([
      "basmati",
      "farine",
      "thai",
    ]);
  });
});
