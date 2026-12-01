import { randomUUID } from "node:crypto";
import { beforeAll, describe, expect, it } from "vitest";
import { asUser, createUser, expectPgError, PG, pool, type TestUser } from "./helpers";

/** 0109 : recettes du foyer (création, modification, suppression, photos). */

let riz: string;
let oeuf: string;
let sel: string;

beforeAll(async () => {
  const { rows } = await pool.query<{ slug: string; id: string }>(
    "select slug, id from public.ingredients where slug in ('riz', 'oeuf', 'sel') and household_id is null",
  );
  const id = (slug: string) => rows.find((r) => r.slug === slug)!.id;
  riz = id("riz");
  oeuf = id("oeuf");
  sel = id("sel");
});

const recipe = (over: Record<string, unknown> = {}) => ({
  title: "Riz sauté de Mamie",
  description: "Le classique du lundi.",
  dish: "plat",
  servings: 2,
  prep_minutes: 10,
  cook_minutes: 15,
  ingredients: [
    { ingredient_id: riz, quantity: 200, unit_code: "g", preparation_note: "cuit la veille" },
    { ingredient_id: oeuf, quantity: 2, unit_code: "piece" },
    { ingredient_id: sel, quantity: null, unit_code: null, is_optional: true },
  ],
  steps: ["Battre les œufs.", "Faire sauter le riz, ajouter les œufs."],
  ...over,
});

const save = (user: TestUser, id: string, payload: object, householdId = user.householdId) =>
  asUser(
    user,
    async (db) =>
      (
        await db.query<{ id: string }>(
          "select public.save_household_recipe($1, $2, $3::jsonb) as id",
          [householdId, id, JSON.stringify(payload)],
        )
      ).rows[0]!.id,
    { commit: true },
  );

const visibleTo = (user: TestUser | null, id: string) =>
  asUser(
    user,
    async (db) =>
      (await db.query("select 1 from public.recipes where id = $1", [id])).rowCount ?? 0,
    user ? {} : { role: "anon" },
  );

async function invite(owner: TestUser, guest: TestUser) {
  const token = await asUser(
    owner,
    async (db) =>
      (
        await db.query<{ token: string }>(
          "select public.create_household_invitation($1, $2) as token",
          [owner.householdId, guest.email],
        )
      ).rows[0]!.token,
    { commit: true },
  );
  await asUser(guest, (db) => db.query("select public.accept_household_invitation($1)", [token]), {
    commit: true,
  });
}

describe("recettes du foyer", () => {
  it("création : publiée, calculée comme une recette du catalogue, visible du seul foyer", async () => {
    const lea = await createUser("lea-recette");
    const autre = await createUser("autre-recette");
    const id = randomUUID();
    expect(await save(lea, id, recipe())).toBe(id);

    const { rows } = await pool.query(
      "select slug, status, source, tags, servings, created_by from public.recipes where id = $1",
      [id],
    );
    expect(rows[0]).toMatchObject({
      slug: `foyer-${id.replaceAll("-", "")}`,
      status: "published",
      source: "user",
      tags: ["plat"],
      servings: 2,
      created_by: lea.id,
    });
    const lines = await pool.query(
      "select quantity_base::float as q, dimension, is_optional, preparation_note from public.recipe_ingredients where recipe_id = $1 order by position",
      [id],
    );
    expect(lines.rows).toEqual([
      { q: 200, dimension: "mass", is_optional: false, preparation_note: "cuit la veille" },
      { q: 2, dimension: "count", is_optional: false, preparation_note: null },
      { q: null, dimension: null, is_optional: true, preparation_note: null },
    ]);
    // Allergènes déduits des ingrédients (œuf).
    const allergens = await pool.query(
      "select allergen_code from public.recipe_allergens where recipe_id = $1",
      [id],
    );
    expect(allergens.rows.map((r) => r.allergen_code)).toContain("eggs");

    expect(await visibleTo(lea, id)).toBe(1);
    expect(await visibleTo(autre, id)).toBe(0);
    expect(await visibleTo(null, id)).toBe(0);
  });

  it("modification par un autre membre du foyer : tout est remplacé", async () => {
    const lea = await createUser("lea-modif");
    const max = await createUser("max-modif");
    await invite(lea, max);
    const id = randomUUID();
    await save(lea, id, recipe());
    await save(
      max,
      id,
      recipe({
        title: "Riz sauté",
        ingredients: [{ ingredient_id: riz, quantity: 1, unit_code: "kg" }],
        steps: ["Tout faire sauter."],
      }),
      lea.householdId,
    );
    const r = await pool.query("select title, created_by from public.recipes where id = $1", [id]);
    expect(r.rows[0]).toEqual({ title: "Riz sauté", created_by: lea.id });
    const n = await pool.query(
      "select (select count(*)::int from public.recipe_ingredients where recipe_id = $1) as i, (select count(*)::int from public.recipe_steps where recipe_id = $1) as s",
      [id],
    );
    expect(n.rows[0]).toEqual({ i: 1, s: 1 });
  });

  it("refuse les saisies invalides, sans rien enregistrer", async () => {
    const lea = await createUser("lea-invalide");
    const cases: object[] = [
      recipe({ title: "R" }),
      recipe({ dish: "aperitif-geant" }),
      recipe({ servings: 0 }),
      recipe({ prep_minutes: 0, cook_minutes: 0 }),
      recipe({ steps: [] }),
      // « 2 pièces » de riz : aucune conversion vers le stock.
      recipe({ ingredients: [{ ingredient_id: riz, quantity: 2, unit_code: "piece" }] }),
      // Sans quantité, l'ingrédient doit être facultatif.
      recipe({ ingredients: [{ ingredient_id: riz, quantity: null, unit_code: null }] }),
      recipe({
        ingredients: [
          { ingredient_id: riz, quantity: 1, unit_code: "kg" },
          { ingredient_id: riz, quantity: 2, unit_code: "kg" },
        ],
      }),
      recipe({ image_path: "autre-foyer/photo.webp" }),
    ];
    for (const payload of cases) {
      const id = randomUUID();
      expect(await expectPgError(save(lea, id, payload))).toBe("AP422");
      expect((await pool.query("select 1 from public.recipes where id = $1", [id])).rowCount).toBe(
        0,
      );
    }
  });

  it("produit d'un autre foyer, recette ou foyer d'un autre : refusé", async () => {
    const lea = await createUser("lea-portee");
    const zoe = await createUser("zoe-portee");
    const tofuZoe = await asUser(
      zoe,
      async (db) =>
        (
          await db.query<{ id: string }>(
            "select public.create_household_ingredient($1, 'Tofu fumé maison', null, 'legumineuses', 'mass') as id",
            [zoe.householdId],
          )
        ).rows[0]!.id,
      { commit: true },
    );
    expect(
      await expectPgError(
        save(
          lea,
          randomUUID(),
          recipe({ ingredients: [{ ingredient_id: tofuZoe, quantity: 100, unit_code: "g" }] }),
        ),
      ),
    ).toBe("AP422");

    // Son propre produit : accepté.
    await save(
      zoe,
      randomUUID(),
      recipe({ ingredients: [{ ingredient_id: tofuZoe, quantity: 100, unit_code: "g" }] }),
    );

    const id = randomUUID();
    await save(lea, id, recipe());
    expect(await expectPgError(save(zoe, id, recipe(), zoe.householdId))).toBe("AP404");
    expect(await expectPgError(save(zoe, randomUUID(), recipe(), lea.householdId))).toBe(
      PG.insufficientPrivilege,
    );
    expect(
      await expectPgError(
        asUser(zoe, (db) => db.query("select public.delete_household_recipe($1)", [id]), {
          commit: true,
        }),
      ),
    ).toBe("AP404");
    // Écriture directe : toujours réservée à l'administrateur.
    expect(
      await asUser(lea, async (db) => {
        const r = await db.query("update public.recipes set title = 'Piraté' where id = $1", [id]);
        return r.rowCount;
      }),
    ).toBe(0);
  });

  it("suppression : effacée, ou retirée si elle a déjà servi dans un menu", async () => {
    const lea = await createUser("lea-suppr-recette");
    const del = (id: string) =>
      asUser(
        lea,
        async (db) =>
          (await db.query("select public.delete_household_recipe($1) as r", [id])).rows[0]!.r,
        { commit: true },
      );

    const libre = randomUUID();
    await save(lea, libre, recipe({ image_path: `${lea.householdId}/${libre}/abcdef12.webp` }));
    expect(await del(libre)).toEqual({
      status: "deleted",
      image_path: `${lea.householdId}/${libre}/abcdef12.webp`,
    });
    expect((await pool.query("select 1 from public.recipes where id = $1", [libre])).rowCount).toBe(
      0,
    );

    const servie = randomUUID();
    await save(lea, servie, recipe());
    const plan = await pool.query<{ id: string }>(
      "insert into public.meal_plans (household_id, week_start, people, meal_count) values ($1, '2026-11-30', 2, 1) returning id",
      [lea.householdId],
    );
    await pool.query(
      "insert into public.meal_plan_entries (plan_id, household_id, position, recipe_id, servings) values ($1, $2, 1, $3, 2)",
      [plan.rows[0]!.id, lea.householdId, servie],
    );
    expect(await del(servie)).toEqual({ status: "archived", image_path: null });
    const r = await pool.query("select status from public.recipes where id = $1", [servie]);
    expect(r.rows[0]!.status).toBe("archived");
    // Retirée : plus modifiable.
    expect(await expectPgError(save(lea, servie, recipe()))).toBe("AP404");

    // Suppression du compte : le foyer part avec ses recettes, même déjà mises au menu.
    await asUser(lea, (db) => db.query("select public.delete_my_account()"), { commit: true });
    expect(
      (await pool.query("select 1 from public.recipes where id = $1", [servie])).rowCount,
    ).toBe(0);
  });

  it("photos : seul le foyer lit, dépose et supprime dans son dossier", async () => {
    const lea = await createUser("lea-photo");
    const zoe = await createUser("zoe-photo");
    const name = `${lea.householdId}/${randomUUID()}/abcdef12.webp`;
    const put = (user: TestUser, n: string) =>
      asUser(
        user,
        (db) =>
          db.query("insert into storage.objects (bucket_id, name) values ('recipe-photos', $1)", [
            n,
          ]),
        { commit: true },
      );
    await put(lea, name);
    expect(await expectPgError(put(zoe, `${lea.householdId}/${randomUUID()}/zzzzzzzz.webp`))).toBe(
      PG.insufficientPrivilege,
    );
    expect(await expectPgError(put(lea, `${lea.householdId}/photo.jpg`))).toBe(
      PG.insufficientPrivilege,
    );
    const sees = (user: TestUser) =>
      asUser(
        user,
        async (db) =>
          (await db.query("select 1 from storage.objects where name = $1", [name])).rowCount,
      );
    expect(await sees(lea)).toBe(1);
    expect(await sees(zoe)).toBe(0);
    expect(
      await asUser(
        zoe,
        async (db) =>
          (await db.query("delete from storage.objects where name = $1", [name])).rowCount,
        { commit: true },
      ),
    ).toBe(0);
  });
});
