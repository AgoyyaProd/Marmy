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
       where n.ingredient_id is null and i.household_id is null order by i.slug collate "C"`,
    );
    expect(rows.map((r) => r.slug)).toEqual([
      // Berbéré, injera, poudre à colombo : trop peu de produits Open Food Facts, ou des
      // produits différents (chips d'injera) (0161).
      "berbere",
      // Bœuf séché salé du Brésil : absent de Ciqual, trop peu de produits Open Food Facts (0157).
      "boeuf-carne-seca",
      // Feuilles de bois d'Inde, brèdes mafane, feuilles de dachine, de manioc et de ndolé,
      // graines de moutarde : absentes de Ciqual et d'Open Food Facts (0161).
      "bois-inde",
      "bredes-mafane",
      // Citrons séchés, feuilles de fenugrec, sumac et grelos : absents de Ciqual, trop peu
      // de produits Open Food Facts (0159, revu en 0162).
      "citron-seche",
      // Citronnelle fraîche, eau de fleur d'oranger, pâte d'ají amarillo : produits Open Food
      // Facts séchés, trop peu nombreux ou absents (0163).
      "citronnelle",
      // Dashi en poudre, doubanjiang : produits Open Food Facts trop disparates (bouillons
      // prêts) ou trop peu nombreux (0158, revu en 0162).
      "dashi",
      "doubanjiang",
      "eau-fleur-oranger",
      // Farine multi-céréales : mélange variable selon la marque, aucun aliment Ciqual.
      "farine-multicereales",
      "fenugrec-feuille",
      "feuille-combava",
      "feuille-dachine",
      "feuille-manioc",
      "feuille-ndole",
      // Feuilles de combava, galanga, ginseng, guascas, jujubes séchées, pâte de crevettes,
      // poudre de massalé, smen : trop peu de produits Open Food Facts (0164).
      "galanga",
      "ginseng",
      "graine-moutarde",
      "grelos",
      "guascas",
      "injera",
      "jujube",
      // Mélange riz-blé-sarrasin : composition variable selon la marque, aucun aliment Ciqual.
      "melange-cereales",
      // Moules pesées avec leur coquille : aucune part comestible sourcée (le poulet entier, lui,
      // est corrigé de sa carcasse depuis 0167).
      "moule",
      // Pâte d'achiote : trois produits seulement sur Open Food Facts (0157).
      "pate-achiote",
      "pate-aji-amarillo",
      "pate-crevette",
      // Piments séchés ancho et guajillo : absents de Ciqual, produits Open Food Facts trop
      // disparates (0157).
      "piment-ancho",
      "piment-guajillo",
      // Poivre du Sichuan : une seule fiche Open Food Facts complète (0162).
      "poivre-sichuan",
      "poudre-colombo",
      "poudre-massale",
      // Salsa Lizano : sept produits aux valeurs incohérentes sur Open Food Facts (0157).
      "salsa-lizano",
      // Sauce piquante au piment de Cayenne : catégorie Open Food Facts trop large, sauces
      // sucrées comprises (0160, revu en 0162).
      "sauce-piquante",
      "smen",
      "sumac",
      // Tomatilles fraîches : absentes de Ciqual (0157).
      "tomatille",
    ]);
  });

  it("garde les valeurs Ciqual sans les deviner, la médiane Open Food Facts à défaut", async () => {
    const { rows } = await pool.query(
      `select i.slug, n.ciqual_code, n.kcal::float as kcal, n.salt_g::float as salt, n.source
       from public.ingredient_nutrition n join public.ingredients i on i.id = n.ingredient_id
       where i.slug in ('riz', 'ricotta', 'sel') order by 1`,
    );
    expect(rows).toEqual([
      // Ciqual donne la ricotta sans énergie : remplacée par la médiane Open Food Facts (0162).
      { slug: "ricotta", ciqual_code: null, kcal: 148, salt: 0.38, source: "Open Food Facts" },
      { slug: "riz", ciqual_code: 9100, kcal: 350, salt: 0.008, source: "Ciqual 2025" },
      { slug: "sel", ciqual_code: 11017, kcal: 0, salt: 97.8, source: "Ciqual 2025" },
    ]);
  });

  it("corrige de l'os les morceaux toujours pesés avec, d'après l'USDA (0167)", async () => {
    const { rows } = await pool.query(
      `select i.slug, n.edible_share::float as share
       from public.ingredient_nutrition n join public.ingredients i on i.id = n.ingredient_id
       where n.edible_share < 1 order by i.slug collate "C"`,
    );
    expect(rows).toEqual([
      { slug: "agneau-cotelette", share: 0.73 },
      { slug: "boeuf-plat-cotes", share: 0.73 },
      { slug: "porc-cote", share: 0.66 },
      { slug: "porc-travers", share: 0.7 },
      { slug: "poulet-cuisse", share: 0.73 },
      { slug: "poulet-entier", share: 0.68 },
      { slug: "veau-jarret", share: 0.71 },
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
