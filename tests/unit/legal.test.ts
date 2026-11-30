import { describe, expect, it } from "vitest";
import { legalGaps, PUBLISHER } from "@/lib/legal";

describe("legalGaps", () => {
  it("liste les informations de l'éditeur non renseignées", () => {
    expect(
      legalGaps({
        ...PUBLISHER,
        legalEntity: "X",
        siret: null,
        address: " ",
        contactEmail: "a@b.fr",
        publicationDirector: "Y",
      }),
    ).toEqual(["siret", "address"]);
  });

  it("ne publie aucune mention légale incomplète", () => {
    expect(legalGaps()).toEqual([]);
  });
});
