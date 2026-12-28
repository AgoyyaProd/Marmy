import { beforeAll, describe, expect, it } from "vitest";
import { asUser, createUser, expectPgError, pool, type TestUser } from "./helpers";

let zoe: TestUser;

beforeAll(async () => {
  zoe = await createUser("zoe-nutrition");
});

describe("valeurs nutritionnelles (Ciqual)", () => {
  it("relie tous les ingrédients sauf ceux sans correspondance honnête", async () => {
    const { rows } = await pool.query<{ slug: string }>(
      `select i.slug from public.ingredients i
       left join public.ingredient_nutrition n on n.ingredient_id = i.id
       where n.ingredient_id is null and i.household_id is null order by 1`,
    );
    expect(rows.map((r) => r.slug)).toEqual([
      // Anis étoilé et poivre du Sichuan : épices absentes de Ciqual (0158).
      "anis-etoile",
      // Berbéré, injera, poudre à colombo : trop peu de produits Open Food Facts, ou des
      // produits différents (chips d'injera) (0161).
      "berbere",
      // Bœuf séché salé du Brésil : absent de Ciqual, trop peu de produits Open Food Facts (0157).
      "boeuf-carne-seca",
      // Feuilles de bois d'Inde, brèdes mafane, feuilles de dachine, de manioc et de ndolé,
      // graines de moutarde : absentes de Ciqual et d'Open Food Facts (0161).
      "bois-inde",
      "bredes-mafane",
      "ciboulette",
      // Citrons séchés, feuilles de fenugrec, sumac, mousserons et grelos : absents de Ciqual,
      // trop peu de produits Open Food Facts (0159).
      "citron-seche",
      // Dashi en poudre, doenjang, doubanjiang : produits Open Food Facts trop disparates
      // (bouillons prêts, ragoûts) ou trop peu nombreux (0158).
      "dashi",
      "doenjang",
      "doubanjiang",
      // Farine multi-céréales : mélange variable selon la marque, aucun aliment Ciqual.
      "farine-multicereales",
      "fenugrec-feuille",
      "feuille-dachine",
      "feuille-manioc",
      "feuille-ndole",
      // Feuilles de riz : absentes de Ciqual (ses galettes de riz sont du riz soufflé).
      "feuille-riz",
      "graine-moutarde",
      "grelos",
      "injera",
      // Mélange riz-blé-sarrasin : composition variable selon la marque, aucun aliment Ciqual.
      "melange-cereales",
      "moule",
      "mousseron",
      // Pâte d'achiote : trois produits seulement sur Open Food Facts (0157).
      "pate-achiote",
      "pate-curry",
      // Piments séchés ancho et guajillo, poblano frais : absents de Ciqual, produits
      // Open Food Facts trop disparates (0157).
      "piment-ancho",
      "piment-guajillo",
      "piment-poblano",
      "poivre-sichuan",
      "poudre-colombo",
      "poulet-entier",
      // Salsa Lizano : sept produits aux valeurs incohérentes sur Open Food Facts (0157).
      "salsa-lizano",
      // Sauce piquante au piment de Cayenne : trois produits seulement sur Open Food Facts (0160).
      "sauce-piquante",
      "sumac",
      "tomate-sechee",
      // Tomatilles fraîches : absentes de Ciqual (0157).
      "tomatille",
    ]);
  });

  it("garde les valeurs Ciqual sans les deviner", async () => {
    const { rows } = await pool.query(
      `select i.slug, n.ciqual_code, n.kcal::float as kcal, n.salt_g::float as salt
       from public.ingredient_nutrition n join public.ingredients i on i.id = n.ingredient_id
       where i.slug in ('riz', 'ricotta', 'sel') order by 1`,
    );
    expect(rows).toEqual([
      { slug: "ricotta", ciqual_code: 19585, kcal: null, salt: 0.27 },
      { slug: "riz", ciqual_code: 9100, kcal: 350, salt: 0.008 },
      { slug: "sel", ciqual_code: 11017, kcal: 0, salt: 97.8 },
    ]);
  });

  it("lecture seule pour les utilisateurs connectés", async () => {
    const { rows } = await asUser(zoe, (db) =>
      db.query("select count(*)::int as n from public.ingredient_nutrition"),
    );
    expect(rows[0].n).toBeGreaterThan(150);
    expect(
      await expectPgError(
        asUser(zoe, (db) => db.query("update public.ingredient_nutrition set kcal = 0")),
      ),
    ).toBe("42501");
  });
});
