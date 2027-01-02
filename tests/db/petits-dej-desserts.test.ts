import { randomUUID } from "node:crypto";
import { beforeAll, describe, expect, it } from "vitest";
import { asUser, createUser, expectPgError, pool, type TestUser } from "./helpers";

/** Petits-déjeuners et desserts : semaine type et cases du menu (0118). */
let lea: TestUser;
let max: TestUser;
let pancakesId: string;
let crumbleId: string;
const WEEK = "2026-12-28";

beforeAll(async () => {
  lea = await createUser("lea-extras");
  max = await createUser("max-extras");
  const id = async (slug: string) =>
    (await pool.query("select id from public.recipes where slug = $1", [slug])).rows[0].id;
  pancakesId = await id("pancakes");
  crumbleId = await id("crumble-pommes");
});

const setSlots = (user: TestUser, slots: string[]) =>
  asUser(
    user,
    (db) =>
      db.query("update public.households set meal_slots = $2 where id = $1", [
        user.householdId,
        slots,
      ]),
    { commit: true },
  );

const extras = (
  user: TestUser,
  rows: { planned_on: string; kind: string; recipe_id: string; servings: number }[],
  replace = false,
  household = lea.householdId,
) =>
  asUser(
    user,
    async (db) =>
      (
        await db.query("select public.meal_extras_set($1, $2, $3, $4) as n", [
          household,
          WEEK,
          JSON.stringify(rows),
          replace,
        ])
      ).rows[0].n as number,
    { commit: true },
  );

const cells = async () =>
  (
    await pool.query(
      `select to_char(planned_on, 'YYYY-MM-DD') as day, kind, r.slug, s.servings
       from public.meal_plan_sides s join public.recipes r on r.id = s.recipe_id
       where s.household_id = $1 and s.week_start = $2 and kind is not null
       order by planned_on, kind`,
      [lea.householdId, WEEK],
    )
  ).rows;

describe("semaine type avec petits-déjeuners et desserts", () => {
  it("accepte les cases petit-déj et dessert à côté des repas", async () => {
    await setSlots(lea, ["mon:dinner", "sat:breakfast", "sun:breakfast", "sun:dessert"]);
    const r = await pool.query("select meal_slots from public.households where id = $1", [
      lea.householdId,
    ]);
    expect(r.rows[0].meal_slots).toContain("sun:dessert");
  });

  it("exige au moins un vrai repas et refuse les codes inconnus", async () => {
    expect(await expectPgError(setSlots(lea, ["sat:breakfast"]))).toBe("23514");
    expect(await expectPgError(setSlots(lea, ["mon:dinner", "mon:gouter"]))).toBe("23514");
  });

  it("accepte aussi les boissons (0125)", async () => {
    await setSlots(lea, ["mon:dinner", "mon:drink", "sun:drink"]);
    const n = await extras(lea, [
      { planned_on: "2026-12-28", kind: "drink", recipe_id: pancakesId, servings: 2 },
    ]);
    expect(n).toBe(1);
    await pool.query(
      "delete from public.meal_plan_sides where household_id = $1 and kind = 'drink'",
      [lea.householdId],
    );
  });
});

describe("petit-déjeuner sucré ou salé", () => {
  it("garde la préférence du foyer, valeurs contrôlées", async () => {
    await asUser(
      lea,
      (db) =>
        db.query("update public.households set breakfast_taste = 'savory' where id = $1", [
          lea.householdId,
        ]),
      { commit: true },
    );
    expect(
      await expectPgError(
        asUser(lea, (db) =>
          db.query("update public.households set breakfast_taste = 'acide' where id = $1", [
            lea.householdId,
          ]),
        ),
      ),
    ).toBe("23514");
  });

  it("cuisines du monde : préférence du foyer, « some » par défaut, valeurs contrôlées", async () => {
    const r = await pool.query("select world_cuisine from public.households where id = $1", [
      lea.householdId,
    ]);
    expect(r.rows[0].world_cuisine).toBe("some");
    await asUser(
      lea,
      (db) =>
        db.query("update public.households set world_cuisine = 'rare' where id = $1", [
          lea.householdId,
        ]),
      { commit: true },
    );
    expect(
      await expectPgError(
        asUser(lea, (db) =>
          db.query("update public.households set world_cuisine = 'jamais' where id = $1", [
            lea.householdId,
          ]),
        ),
      ),
    ).toBe("23514");
  });

  it("les petits-déjeuners salés du catalogue portent le tag « sale »", async () => {
    const r = await pool.query(
      `select slug from public.recipes
       where status = 'published' and 'petit-dejeuner' = any(tags) and 'sale' = any(tags)`,
    );
    expect(r.rows.map((x) => x.slug)).toContain("oeufs-coque-mouillettes");
    expect(r.rows.map((x) => x.slug)).not.toContain("pancakes");
  });
});

describe("cases petit-déj et dessert du menu", () => {
  it("remplit des cases, une recette par case", async () => {
    const n = await extras(lea, [
      { planned_on: "2027-01-02", kind: "breakfast", recipe_id: pancakesId, servings: 2 },
      { planned_on: "2027-01-03", kind: "dessert", recipe_id: crumbleId, servings: 6 },
    ]);
    expect(n).toBe(2);
    // Changer la recette d'une case : l'ancienne est retirée.
    await extras(lea, [
      { planned_on: "2027-01-03", kind: "dessert", recipe_id: pancakesId, servings: 4 },
    ]);
    expect(await cells()).toEqual([
      { day: "2027-01-02", kind: "breakfast", slug: "pancakes", servings: 2 },
      { day: "2027-01-03", kind: "dessert", slug: "pancakes", servings: 4 },
    ]);
  });

  it("un nouveau menu vide la semaine mais garde ce qui est cuisiné", async () => {
    const cooked = (
      await pool.query(
        `select id from public.meal_plan_sides
         where household_id = $1 and planned_on = '2027-01-02' and kind = 'breakfast'`,
        [lea.householdId],
      )
    ).rows[0].id;
    // Cuisinée sans rien retirer du garde-manger (rien en stock).
    await asUser(
      lea,
      (db) =>
        db.query("select public.meal_side_cook($1, $2, '[]', '[]', $3)", [
          lea.householdId,
          cooked,
          randomUUID(),
        ]),
      { commit: true },
    );
    await extras(
      lea,
      [
        { planned_on: "2027-01-02", kind: "breakfast", recipe_id: crumbleId, servings: 2 },
        { planned_on: "2027-01-01", kind: "dessert", recipe_id: crumbleId, servings: 6 },
      ],
      true,
    );
    expect(await cells()).toEqual([
      { day: "2027-01-01", kind: "dessert", slug: "crumble-pommes", servings: 6 },
      { day: "2027-01-02", kind: "breakfast", slug: "pancakes", servings: 2 },
    ]);
    // Une case seule déjà cuisinée : refusée.
    expect(
      await expectPgError(
        extras(lea, [
          { planned_on: "2027-01-02", kind: "breakfast", recipe_id: crumbleId, servings: 2 },
        ]),
      ),
    ).toBe("AP409");
  });

  it("refuse un jour hors de la semaine et un autre foyer", async () => {
    expect(
      await expectPgError(
        extras(lea, [
          { planned_on: "2027-01-04", kind: "dessert", recipe_id: crumbleId, servings: 6 },
        ]),
      ),
    ).toBe("23514");
    expect(
      await expectPgError(
        extras(max, [
          { planned_on: "2027-01-01", kind: "dessert", recipe_id: crumbleId, servings: 6 },
        ]),
      ),
    ).toBe("AP404");
  });

  it("une case est unique même ajoutée à la main", async () => {
    expect(
      await expectPgError(
        asUser(
          lea,
          (db) =>
            db.query(
              `insert into public.meal_plan_sides
                 (household_id, week_start, recipe_id, servings, planned_on, kind, idempotency_key)
               values ($1, $2, $3, 6, '2027-01-01', 'dessert', $4)`,
              [lea.householdId, WEEK, crumbleId, randomUUID()],
            ),
          { commit: true },
        ),
      ),
    ).toBe("23505");
  });
});
