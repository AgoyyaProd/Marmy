import "server-only";
import { createSupabaseServerClient } from "@/server/supabase/server";

export interface HouseholdProductRequest {
  id: string;
  name: string;
  family: string | null;
  category: string;
  dimension: "mass" | "volume" | "count";
  createdAt: string;
}

/**
 * Produits créés par les foyers (0105), à ajouter au catalogue commun. Réservé à
 * l'administrateur : null pour tout autre compte (la page répond alors « introuvable »).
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
      .select("id, name, parent_id, category, default_dimension, created_at")
      .not("household_id", "is", null)
      .order("created_at", { ascending: false }),
    supabase.from("ingredient_families").select("id, name"),
  ]);
  if (products.error)
    throw new Error(`Lecture des demandes impossible : ${products.error.message}`);
  if (families.error)
    throw new Error(`Lecture des familles impossible : ${families.error.message}`);
  const familyName = new Map(families.data.map((f) => [f.id, f.name]));
  return products.data.map((p) => ({
    id: p.id,
    name: p.name,
    family: p.parent_id ? (familyName.get(p.parent_id) ?? null) : null,
    category: p.category,
    dimension: p.default_dimension,
    createdAt: p.created_at,
  }));
}
