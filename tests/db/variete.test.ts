import { describe, expect, it } from "vitest";
import { familyOf } from "@/domain/planning/variety";
import { pool } from "./helpers";

describe("familles de variété du catalogue", () => {
  it("chaque viande, poisson ou légumineuse d'une recette publiée a une famille", async () => {
    const { rows } = await pool.query<{ slug: string }>(
      `select distinct i.slug from public.recipes r
       join public.recipe_ingredients ri on ri.recipe_id = r.id and not ri.is_optional
       join public.ingredients i on i.id = ri.ingredient_id
       where r.status = 'published' and r.household_id is null
         and i.category in ('viandes', 'poissons', 'legumineuses')
         and i.slug not in ('houmous') order by 1`,
    );
    expect(rows.length).toBeGreaterThan(40);
    expect(rows.filter((r) => familyOf(r.slug) === null).map((r) => r.slug)).toEqual([]);
  });
});
