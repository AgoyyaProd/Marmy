import { randomUUID } from "node:crypto";
import { describe, expect, it } from "vitest";
import { asUser, createUser, expectPgError, PG, pool, type TestUser } from "./helpers";

/** 0107 : suppression de son compte par l'utilisateur. */

const deleteAccount = (user: TestUser) =>
  asUser(user, (db) => db.query("select public.delete_my_account()"), { commit: true });

const count = async (sql: string, params: unknown[]) =>
  (await pool.query<{ n: number }>(`select count(*)::int as n from ${sql}`, params)).rows[0]!.n;

async function invite(owner: TestUser, email: string): Promise<string> {
  return asUser(
    owner,
    async (db) =>
      (
        await db.query<{ token: string }>(
          "select public.create_household_invitation($1, $2) as token",
          [owner.householdId, email],
        )
      ).rows[0]!.token,
    { commit: true },
  );
}

describe("suppression de compte", () => {
  it("compte seul : le foyer et toutes ses données disparaissent, journal compris", async () => {
    const solo = await createUser("solo-suppr");
    const riz = (await pool.query("select id from public.ingredients where slug = 'riz'")).rows[0]
      .id;
    await asUser(
      solo,
      (db) =>
        db.query(
          "select public.pantry_add_item($1, $2, 'pantry', 500, 'g', null, null, false, $3)",
          [solo.householdId, riz, randomUUID()],
        ),
      { commit: true },
    );
    await asUser(
      solo,
      (db) =>
        db.query(
          "select public.create_household_ingredient($1, 'Torti maison', null, 'feculents', 'mass')",
          [solo.householdId],
        ),
      { commit: true },
    );
    expect(await count("public.stock_movements where household_id = $1", [solo.householdId])).toBe(
      1,
    );

    await deleteAccount(solo);

    expect(await count("auth.users where id = $1", [solo.id])).toBe(0);
    expect(await count("public.profiles where id = $1", [solo.id])).toBe(0);
    expect(await count("public.households where id = $1", [solo.householdId])).toBe(0);
    expect(await count("public.pantry_items where household_id = $1", [solo.householdId])).toBe(0);
    expect(await count("public.stock_movements where household_id = $1", [solo.householdId])).toBe(
      0,
    );
    expect(await count("public.ingredients where household_id = $1", [solo.householdId])).toBe(0);
  });

  it("foyer partagé : il reste aux autres membres, la propriété passe au plus ancien", async () => {
    const lea = await createUser("lea-suppr");
    const max = await createUser("max-suppr");
    const zoe = await createUser("zoe-suppr");
    for (const guest of [max, zoe]) {
      const token = await invite(lea, guest.email);
      await asUser(
        guest,
        (db) => db.query("select public.accept_household_invitation($1)", [token]),
        {
          commit: true,
        },
      );
    }
    // Invitation en attente envoyée par Léa, et une adressée à Léa par un autre foyer.
    await invite(lea, `pending-${randomUUID().slice(0, 8)}@test.local`);
    await invite(max, lea.email);

    await deleteAccount(lea);

    expect(await count("auth.users where id = $1", [lea.id])).toBe(0);
    expect(await count("public.households where id = $1", [lea.householdId])).toBe(1);
    const { rows } = await pool.query(
      "select user_id, role from public.household_members where household_id = $1 order by joined_at",
      [lea.householdId],
    );
    expect(rows).toEqual([
      { user_id: max.id, role: "owner" },
      { user_id: zoe.id, role: "member" },
    ]);
    // Plus aucune invitation envoyée par Léa ni adressée à son e-mail.
    expect(
      await count("public.household_invitations where household_id = $1", [lea.householdId]),
    ).toBe(0);
    expect(await count("public.household_invitations where email = $1", [lea.email])).toBe(0);
    // Max garde son propre foyer.
    expect(await count("public.households where id = $1", [max.householdId])).toBe(1);
  });

  it("visiteur et administrateur : refusé", async () => {
    expect(
      await expectPgError(
        asUser(null, (db) => db.query("select public.delete_my_account()"), { role: "anon" }),
      ),
    ).toBe(PG.insufficientPrivilege);

    const admin = await createUser("admin-suppr");
    await pool.query("insert into public.app_admins (user_id) values ($1)", [admin.id]);
    expect(await expectPgError(deleteAccount(admin))).toBe("AP403");
    expect(await count("auth.users where id = $1", [admin.id])).toBe(1);
  });
});
