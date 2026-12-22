import { describe, expect, it } from "vitest";
import {
  PANTRY_CAP,
  PANTRY_CAP_WASTE,
  pantryPreference,
  pantryScore,
  type PlanCandidate,
} from "@/domain/planning/generate";
import { familyOf, varietyKeys } from "@/domain/planning/variety";

describe("familles de variété", () => {
  it("couvre les variantes et morceaux ajoutés au fil des lots", () => {
    expect(familyOf("spaghetti")).toBe("feculent:pates");
    expect(familyOf("pates-lasagne")).toBe("feculent:pates");
    expect(familyOf("riz-basmati")).toBe("feculent:riz");
    expect(familyOf("poulet-cuit")).toBe("proteine:volaille");
    expect(familyOf("poulet-pilon")).toBe("proteine:volaille");
    expect(familyOf("canard-magret")).toBe("proteine:volaille");
    expect(familyOf("boeuf-paleron")).toBe("proteine:boeuf");
    expect(familyOf("veau-escalope")).toBe("proteine:boeuf");
    expect(familyOf("porc")).toBe("proteine:porc");
    expect(familyOf("porc-travers")).toBe("proteine:porc");
    expect(familyOf("agneau-cotelette")).toBe("proteine:agneau");
  });

  it("wraps, sandwichs et tartes forment leur propre famille", () => {
    expect(varietyKeys(["tortilla", "poulet-filet"])).toEqual([
      "base:galette",
      "proteine:volaille",
    ]);
    expect(familyOf("pain-de-mie")).toBe("base:pain");
    expect(familyOf("muffin-anglais")).toBe("base:pain");
    expect(familyOf("pate-brisee")).toBe("base:tarte");
  });

  it("ignore les ingrédients sans famille (farine, légumes…) et les faux préfixes", () => {
    expect(varietyKeys(["farine", "carotte", "oignon"])).toEqual([]);
    expect(familyOf("rizotto")).toBeNull();
  });
});

describe("plafond du garde-manger", () => {
  const base: PlanCandidate = {
    id: "x",
    costPerServingMillicents: null,
    missingPrices: 0,
    priorityUses: 3,
    freshUses: 3,
    stockCoverage: 1,
    varietyKeys: [],
  };

  it("un plat qui couvre beaucoup de stock ne domine plus tout le tirage", () => {
    expect(pantryScore(base)).toBeGreaterThan(PANTRY_CAP);
    expect(pantryPreference(pantryScore(base), new Set())).toBe(PANTRY_CAP);
    expect(pantryPreference(pantryScore(base), new Set(["moins_gaspiller"]))).toBe(
      PANTRY_CAP_WASTE,
    );
  });

  it("« moins gaspiller » renforce le bonus sous le plafond", () => {
    expect(pantryPreference(2, new Set(["moins_gaspiller"]))).toBe(3);
    expect(pantryPreference(2, new Set())).toBe(2);
  });
});
