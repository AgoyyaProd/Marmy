import { describe, expect, it } from "vitest";
import { pool } from "./helpers";

const FLOURS = [
  "farine",
  "farine-pain",
  "farine-bise",
  "farine-semi-complete",
  "farine-complete",
  "farine-levure",
  "farine-seigle",
  "farine-epeautre",
  "farine-orge",
  "farine-sarrasin",
  "farine-mais",
  "farine-riz",
  "farine-millet",
  "farine-pois-chiche",
  "farine-chataigne",
  "farine-soja",
];
const GLUTEN = new Set([
  "farine",
  "farine-pain",
  "farine-bise",
  "farine-semi-complete",
  "farine-complete",
  "farine-levure",
  "farine-seigle",
  "farine-epeautre",
  "farine-orge",
]);

describe("farines", () => {
  it("chaque farine est un ingrédient distinct, en masse, avec nutrition et source de prix", async () => {
    const { rows } = await pool.query(
      `select i.slug, i.parent_id, i.default_dimension, i.category, n.ciqual_code, s.kind,
         coalesce((select array_agg(a.allergen_code order by a.allergen_code)
            from public.ingredient_allergens a where a.ingredient_id = i.id), '{}') as allergens
       from public.ingredients i
       left join public.ingredient_nutrition n on n.ingredient_id = i.id
       left join public.ingredient_price_sources s on s.ingredient_id = i.id
       where i.slug = any($1)`,
      [FLOURS],
    );
    expect(rows.map((r) => r.slug).sort()).toEqual([...FLOURS].sort());
    for (const r of rows) {
      expect(r.parent_id, r.slug).toBeNull();
      expect(r.default_dimension, r.slug).toBe("mass");
      expect(r.category, r.slug).toBe("feculents");
      expect(r.ciqual_code, r.slug).not.toBeNull();
      expect(r.kind, r.slug).not.toBeNull();
      if (GLUTEN.has(r.slug)) expect(r.allergens, r.slug).toEqual(["gluten"]);
      else if (r.slug === "farine-soja") expect(r.allergens).toEqual(["soy"]);
      else expect(r.allergens, r.slug).toEqual([]);
    }
  });

  it("les noms des paquets mènent à la bonne farine", async () => {
    const cases: [string, string][] = [
      ["Farine", "farine"],
      ["Farine de blé T55", "farine"],
      ["Farine T45", "farine"],
      ["Farine à pain", "farine-pain"],
      ["Farine de pain", "farine-pain"],
      ["Farine T65", "farine-pain"],
      ["Farine complète", "farine-complete"],
      ["Farine de seigle", "farine-seigle"],
      ["Farine d'épeautre", "farine-epeautre"],
      ["Farine de blé noir", "farine-sarrasin"],
      ["Farine de pois chiches", "farine-pois-chiche"],
    ];
    for (const [alias, slug] of cases) {
      const { rows } = await pool.query(
        `select i.slug from public.ingredient_aliases a
         join public.ingredients i on i.id = a.ingredient_id
         where a.alias_normalized = public.normalize_alias($1)`,
        [alias],
      );
      expect(
        rows.map((r) => r.slug),
        alias,
      ).toEqual([slug]);
    }
  });

  it("les recettes existantes gardent la farine de blé", async () => {
    const { rows } = await pool.query(
      `select i.slug, count(*)::int n from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where i.slug like 'farine%'
         and r.slug not in ('galette-complete-sarrasin', 'pain-complet-maison',
           'pain-campagne-seigle', 'chapatis-farine-complete',
           'chakalaka-saucisses-pap', 'arepas-reina-pepiada-poulet-avocat',
           'pupusas-fromage-haricots-curtido', 'feijoada-haricots-noirs-porc', 'picanha-farofa-vinagrete',
           'banh-xeo-crepe-crevettes-porc', 'karantika-flan-pois-chiche-salade',
           'nyama-choma-ugali-kachumbari', 'sukuma-wiki-ugali-oeufs', 'amiwo-pate-mais-rouge-poulet',
           'shiro-wat-pois-chiches-oeufs', 'karjalanpiirakka-riz-beurre-oeuf',
           'feroce-avocat-morue-farine-manioc', 'sopes-chorizo-haricots-salade',
           'champurrado-chocolat-mais-cannelle', 'kathi-roll-poulet-chapati-oignon',
           'aloo-paratha-pommes-de-terre-yaourt', 'shrimp-and-grits-crevettes-semoule-mais',
           'sbrisolona-amandes-farine-mais', 'castagnaccio-chataigne-pignons-noix-romarin')
       group by i.slug`,
    );
    expect(rows).toEqual([{ slug: "farine", n: expect.any(Number) }]);
    // Seule exception : la galette bretonne (0120) est au sarrasin, sinon ce n'en est pas une.
    const galette = await pool.query(
      `select i.slug from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'galette-complete-sarrasin' and i.slug like 'farine%'`,
    );
    expect(galette.rows).toEqual([{ slug: "farine-sarrasin" }]);
    // Et le pain complet (0129), à la farine complète.
    const complet = await pool.query(
      `select i.slug from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'pain-complet-maison' and i.slug like 'farine%' order by 1`,
    );
    expect(complet.rows).toEqual([{ slug: "farine" }, { slug: "farine-complete" }]);
    // Le pain de campagne au seigle et les chapatis à la farine complète (0130).
    const autres = await pool.query(
      `select r.slug, string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug in ('pain-campagne-seigle', 'chapatis-farine-complete') and i.slug like 'farine%'
       group by r.slug order by r.slug`,
    );
    expect(autres.rows).toEqual([
      { slug: "chapatis-farine-complete", farines: "farine-complete" },
      { slug: "pain-campagne-seigle", farines: "farine,farine-seigle" },
    ]);
    // Le pap sud-africain du chakalaka (0133) est une bouillie de farine de maïs.
    const pap = await pool.query(
      `select i.slug from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'chakalaka-saucisses-pap' and i.slug like 'farine%'`,
    );
    expect(pap.rows).toEqual([{ slug: "farine-mais" }]);
    // Arepas et pupusas (0139) à la farine de maïs précuite ; la farofa brésilienne, à la farine
    // de manioc.
    const latino = await pool.query(
      `select r.slug, string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug in ('arepas-reina-pepiada-poulet-avocat', 'pupusas-fromage-haricots-curtido',
           'feijoada-haricots-noirs-porc', 'picanha-farofa-vinagrete') and i.slug like 'farine%'
       group by r.slug order by r.slug`,
    );
    expect(latino.rows).toEqual([
      { slug: "arepas-reina-pepiada-poulet-avocat", farines: "farine-mais" },
      { slug: "feijoada-haricots-noirs-porc", farines: "farine-manioc" },
      { slug: "picanha-farofa-vinagrete", farines: "farine-manioc" },
      { slug: "pupusas-fromage-haricots-curtido", farines: "farine-mais" },
    ]);
    // La crêpe vietnamienne bánh xèo (0140) est à la farine de riz.
    const banhXeo = await pool.query(
      `select i.slug from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'banh-xeo-crepe-crevettes-porc' and i.slug like 'farine%'`,
    );
    expect(banhXeo.rows).toEqual([{ slug: "farine-riz" }]);
    // La karantika algérienne (0141) est un flan de farine de pois chiches.
    const karantika = await pool.query(
      `select i.slug from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'karantika-flan-pois-chiche-salade' and i.slug like 'farine%'`,
    );
    expect(karantika.rows).toEqual([{ slug: "farine-pois-chiche" }]);
    // L'ugali et l'amiwo (0143) sont des pâtes de farine de maïs ; le shiro, de farine de pois chiches.
    const afrique = await pool.query(
      `select r.slug, string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug in ('nyama-choma-ugali-kachumbari', 'sukuma-wiki-ugali-oeufs', 'amiwo-pate-mais-rouge-poulet',
           'shiro-wat-pois-chiches-oeufs') and i.slug like 'farine%'
       group by r.slug order by r.slug`,
    );
    expect(afrique.rows).toEqual([
      { slug: "amiwo-pate-mais-rouge-poulet", farines: "farine-mais" },
      { slug: "nyama-choma-ugali-kachumbari", farines: "farine-mais" },
      { slug: "shiro-wat-pois-chiches-oeufs", farines: "farine-pois-chiche" },
      { slug: "sukuma-wiki-ugali-oeufs", farines: "farine-mais" },
    ]);
    const nord = await pool.query(
      `select string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'karjalanpiirakka-riz-beurre-oeuf' and i.slug like 'farine%'`,
    );
    expect(nord.rows).toEqual([{ farines: "farine,farine-seigle" }]);
    const antilles = await pool.query(
      `select string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'feroce-avocat-morue-farine-manioc' and i.slug like 'farine%'`,
    );
    expect(antilles.rows).toEqual([{ farines: "farine-manioc" }]);
    const mexique = await pool.query(
      `select r.slug, string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug in ('sopes-chorizo-haricots-salade', 'champurrado-chocolat-mais-cannelle')
         and i.slug like 'farine%'
       group by r.slug order by r.slug`,
    );
    expect(mexique.rows).toEqual([
      { slug: "champurrado-chocolat-mais-cannelle", farines: "farine-mais" },
      { slug: "sopes-chorizo-haricots-salade", farines: "farine-mais" },
    ]);
    const inde = await pool.query(
      `select r.slug, string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug in ('kathi-roll-poulet-chapati-oignon', 'aloo-paratha-pommes-de-terre-yaourt')
         and i.slug like 'farine%'
       group by r.slug order by r.slug`,
    );
    expect(inde.rows).toEqual([
      { slug: "aloo-paratha-pommes-de-terre-yaourt", farines: "farine-complete" },
      { slug: "kathi-roll-poulet-chapati-oignon", farines: "farine-complete" },
    ]);
    const amerique = await pool.query(
      `select string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug = 'shrimp-and-grits-crevettes-semoule-mais' and i.slug like 'farine%'`,
    );
    expect(amerique.rows).toEqual([{ farines: "farine-mais" }]);
    const italie = await pool.query(
      `select r.slug, string_agg(i.slug, ',' order by i.slug) farines from public.recipe_ingredients ri
       join public.ingredients i on i.id = ri.ingredient_id
       join public.recipes r on r.id = ri.recipe_id
       where r.slug in ('sbrisolona-amandes-farine-mais', 'castagnaccio-chataigne-pignons-noix-romarin')
         and i.slug like 'farine%'
       group by r.slug order by r.slug`,
    );
    expect(italie.rows).toEqual([
      { slug: "castagnaccio-chataigne-pignons-noix-romarin", farines: "farine-chataigne" },
      { slug: "sbrisolona-amandes-farine-mais", farines: "farine,farine-mais" },
    ]);
  });
});
