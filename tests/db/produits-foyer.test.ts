import { randomUUID } from "node:crypto";
import { beforeAll, describe, expect, it } from "vitest";
import { asUser, createUser, expectPgError, pool, type TestUser } from "./helpers";

/** 0104 et 0105 : familles interchangeables et produits créés par un foyer. */
let lea: TestUser;
let max: TestUser;
let pates: string;

const create = (
  user: TestUser,
  household: string,
  name: string,
  family: string | null,
  category: string | null = null,
  dimension: string | null = null,
) =>
  asUser(
    user,
    async (db) =>
      (
        await db.query("select public.create_household_ingredient($1, $2, $3, $4, $5) as id", [
          household,
          name,
          family,
          category,
          dimension,
        ])
      ).rows[0].id as string,
    { commit: true },
  );

beforeAll(async () => {
  lea = await createUser("lea-produits");
  max = await createUser("max-produits");
  pates = (await pool.query("select id from public.ingredients where slug = 'pates'")).rows[0].id;
});

describe("familles interchangeables", () => {
  it("pâtes et riz seulement", async () => {
    const { rows } = await pool.query(
      "select slug from public.ingredients where variants_interchangeable order by slug",
    );
    expect(rows.map((r) => r.slug)).toEqual(["pates", "riz"]);
  });
});

describe("produits du foyer", () => {
  it("création dans une famille : variante des pâtes, privée au foyer", async () => {
    const id = await create(lea, lea.householdId, "  Tortellinis   ricotta ", pates);
    const { rows } = await pool.query(
      `select name, parent_id, category, default_dimension, household_id, is_validated,
         (select count(*)::int from public.ingredient_aliases a where a.ingredient_id = i.id) as aliases
       from public.ingredients i where id = $1`,
      [id],
    );
    expect(rows[0]).toMatchObject({
      name: "Tortellinis ricotta",
      parent_id: pates,
      category: "feculents",
      default_dimension: "mass",
      household_id: lea.householdId,
      is_validated: false,
      aliases: 0,
    });
    // Même nom (accents, casse) : le même produit.
    expect(
      await create(lea, lea.householdId, "tortellinis RICOTTA", null, "feculents", "mass"),
    ).toBe(id);
  });

  it("un nom du catalogue commun renvoie le produit commun", async () => {
    const id = await create(lea, lea.householdId, "Farfalles", null, "feculents", "mass");
    const { rows } = await pool.query("select slug from public.ingredients where id = $1", [id]);
    expect(rows[0].slug).toBe("farfalle");
  });

  it("sans famille : rayon et unité obligatoires", async () => {
    expect(await expectPgError(create(lea, lea.householdId, "Kombucha maison", null))).toBe(
      "AP422",
    );
    const id = await create(lea, lea.householdId, "Kombucha maison", null, "boissons", "volume");
    expect(id).toBeTruthy();
  });

  it("invisible des autres foyers et des visiteurs ; l'admin la voit", async () => {
    const id = await create(lea, lea.householdId, "Campanelle", pates);
    const seenBy = async (user: TestUser) =>
      asUser(
        user,
        async (db) =>
          (await db.query("select count(*)::int as n from public.ingredients where id = $1", [id]))
            .rows[0].n,
      );
    expect(await seenBy(lea)).toBe(1);
    expect(await seenBy(max)).toBe(0);
    const client = await pool.connect();
    try {
      await client.query("begin");
      await client.query("set local role anon");
      const n = (
        await client.query("select count(*)::int as n from public.ingredients where id = $1", [id])
      ).rows[0].n;
      expect(n).toBe(0);
    } finally {
      await client.query("rollback");
      client.release();
    }
  });

  it("un autre foyer ne peut ni créer chez Léa ni utiliser son produit", async () => {
    expect(await expectPgError(create(max, lea.householdId, "Orzo", pates))).toBe("42501");
    const id = await create(lea, lea.householdId, "Gnocchetti", pates);
    const err = await expectPgError(
      asUser(max, (db) =>
        db.query(
          `select public.pantry_add_item($1, $2, 'pantry', 500, 'g', null, null, false, $3)`,
          [max.householdId, id, randomUUID()],
        ),
      ),
    );
    expect(err).toBe("AP422");
    // Léa, elle, le range dans son garde-manger.
    await asUser(lea, (db) =>
      db.query(`select public.pantry_add_item($1, $2, 'pantry', 500, 'g', null, null, false, $3)`, [
        lea.householdId,
        id,
        randomUUID(),
      ]),
    );
  });

  it("une recette du catalogue ne peut pas utiliser un produit de foyer", async () => {
    const id = await create(lea, lea.householdId, "Pâtes de Léa", pates);
    const recipe = (
      await pool.query("select id from public.recipes where household_id is null limit 1")
    ).rows[0].id;
    await expect(
      pool.query(
        `insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, position)
         values ($1, $2, 100, 'g', 99)`,
        [recipe, id],
      ),
    ).rejects.toMatchObject({ code: "AP422" });
  });

  it("familles proposées : produits communs qui ont des variantes", async () => {
    const names = await asUser(lea, async (db) =>
      (await db.query("select name from public.ingredient_families order by name")).rows.map(
        (r) => r.name,
      ),
    );
    expect(names).toContain("Pâtes");
    expect(names).toContain("Riz");
  });
});

describe("passage au catalogue commun (0106)", () => {
  it("stock, prix et exclusions basculent ; le journal reste ; le nom mène au produit commun", async () => {
    const id = await create(lea, lea.householdId, "Fregola", pates);
    await asUser(
      lea,
      async (db) => {
        await db.query(
          `select public.pantry_add_item($1, $2, 'pantry', 400, 'g', null, null, false, $3)`,
          [lea.householdId, id, randomUUID()],
        );
        await db.query(
          `insert into public.household_prices (household_id, ingredient_id, dimension, cents_per_ref)
           values ($1, $2, 'mass', 450)`,
          [lea.householdId, id],
        );
      },
      { commit: true },
    );
    // L'administrateur ajoute le produit commun puis promeut celui du foyer (migration).
    const global = (
      await pool.query(
        `insert into public.ingredients (slug, name, category, default_dimension, is_validated, parent_id)
         values ('fregola-test', 'Fregola sarda', 'feculents', 'mass', true, $1) returning id`,
        [pates],
      )
    ).rows[0].id;
    await pool.query(
      "insert into public.ingredient_aliases (alias_normalized, ingredient_id) values (public.normalize_alias('Fregola'), $1)",
      [global],
    );
    // Comme tout produit du catalogue : nutrition et source de prix (gardes du référentiel).
    await pool.query(
      `insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
         proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
       select $1, ciqual_code, ciqual_name, kcal, proteins_g, carbs_g, sugars_g, fat_g,
         saturated_fat_g, fiber_g, salt_g from public.ingredient_nutrition where ingredient_id = $2`,
      [global, pates],
    );
    await pool.query(
      `insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
       values ($1, 'none', array[]::text[], false)`,
      [global],
    );
    const n = (
      await pool.query("select public.promote_household_ingredients($1, $2) as n", [global, [id]])
    ).rows[0].n;
    expect(n).toBe(1);

    const after = await pool.query(
      `select
         (select count(*)::int from public.pantry_items where ingredient_id = $1) as stock_global,
         (select count(*)::int from public.pantry_items where ingredient_id = $2) as stock_prive,
         (select count(*)::int from public.household_prices where ingredient_id = $1) as prix,
         (select count(*)::int from public.stock_movements where ingredient_id = $2) as journal,
         (select merged_into from public.ingredients where id = $2) as merged`,
      [global, id],
    );
    expect(after.rows[0]).toEqual({
      stock_global: 1,
      stock_prive: 0,
      prix: 1,
      journal: 1,
      merged: global,
    });
    // Recréer le même nom renvoie désormais le produit commun.
    expect(await create(lea, lea.householdId, "fregola", pates)).toBe(global);
  });

  it("aucun compte de l'application ne peut promouvoir", async () => {
    const err = await expectPgError(
      asUser(lea, (db) =>
        db.query("select public.promote_household_ingredients($1, $2)", [pates, [pates]]),
      ),
    );
    expect(err).toBe("42501");
  });
});
