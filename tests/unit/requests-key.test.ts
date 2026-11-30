import { describe, expect, it } from "vitest";
import { requestKey } from "@/lib/product-requests";

describe("regroupement des demandes de produits", () => {
  it("casse, accents et pluriel simple", () => {
    expect(requestKey("Tortellinis")).toBe(requestKey("tortellini"));
    expect(requestKey("Pâtes Campanelle")).toBe(requestKey("pates campanelles"));
    expect(requestKey("Tortellinis ricotta")).not.toBe(requestKey("Tortellinis"));
  });
});
