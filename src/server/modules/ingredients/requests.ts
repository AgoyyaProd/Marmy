import "server-only";
import { requestKey } from "@/lib/product-requests";
import { createSupabaseServerClient } from "@/server/supabase/server";

export interface HouseholdProductRequest {
  /** Nom le plus fréquent du groupe. */
  name: string;
  /** Autres graphies rencontrées. */
  otherNames: string[];
  family: string | null;
  category: string;
  dimension: "mass" | "volume" | "count";
  /** Nombre de foyers qui ont créé ce produit (aucun foyer n'est nommé). */
  households: number;
  firstAt: string;
  lastAt: string;
}

/**
 * Produits créés par les foyers (0105) et pas encore passés au catalogue commun (0106),
 * regroupés par nom, du plus demandé au moins demandé. Réservé à l'administrateur : null pour
 * tout autre compte (la page répond alors « introuvable »).
 */
export async function getHouseholdProductRequests(): Promise<HouseholdProductRequest[] | null> {
  const supabase = await createSupabaseServerClient();
  const admin = await supabase.rpc("is_app_admin");
  if (admin.error)
    throw new Error(`Vérification administrateur impossible : ${admin.error.message}`);
  if (!admin.data) return null;
  const [products, families] = await Promise.all([
    supabase
      .from("ingredients")
      .select("name, parent_id, category, default_dimension, household_id, created_at")
      .not("household_id", "is", null)
      .is("merged_into", null),
    supabase.from("ingredient_families").select("id, name"),
  ]);
  if (products.error)
    throw new Error(`Lecture des demandes impossible : ${products.error.message}`);
  if (families.error)
    throw new Error(`Lecture des familles impossible : ${families.error.message}`);
  const familyName = new Map(families.data.map((f) => [f.id, f.name]));

  const groups = new Map<string, (typeof products.data)[number][]>();
  for (const p of products.data) {
    const key = requestKey(p.name);
    groups.set(key, [...(groups.get(key) ?? []), p]);
  }
  const out: HouseholdProductRequest[] = [];
  for (const rows of groups.values()) {
    const names = new Map<string, number>();
    for (const r of rows) names.set(r.name, (names.get(r.name) ?? 0) + 1);
    const byCount = [...names].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], "fr"));
    const first = rows.find((r) => r.name === byCount[0]![0])!;
    const dates = rows.map((r) => r.created_at).sort();
    out.push({
      name: byCount[0]![0],
      otherNames: byCount.slice(1).map(([n]) => n),
      family: first.parent_id ? (familyName.get(first.parent_id) ?? null) : null,
      category: first.category,
      dimension: first.default_dimension,
      households: new Set(rows.map((r) => r.household_id)).size,
      firstAt: dates[0]!,
      lastAt: dates[dates.length - 1]!,
    });
  }
  return out.sort((a, b) => b.households - a.households || b.lastAt.localeCompare(a.lastAt));
}
