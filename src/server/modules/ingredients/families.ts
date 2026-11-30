import "server-only";
import type { Supabase } from "@/server/modules/recipes/queries";
import type { FamilyOf } from "@/domain/shopping";

/**
 * Variantes des familles interchangeables (pâtes, riz : migration 0104), variante → famille.
 * Une recette qui demande une variante précise accepte ses sœurs en stock.
 */
export async function loadInterchangeableFamilies(supabase: Supabase): Promise<FamilyOf> {
  const families = await supabase
    .from("ingredients")
    .select("id")
    .eq("variants_interchangeable", true);
  if (families.error) {
    throw new Error(`Lecture des familles d'ingrédients impossible : ${families.error.message}`);
  }
  const ids = families.data.map((f) => f.id);
  if (ids.length === 0) return new Map();
  const members = await supabase.from("ingredients").select("id, parent_id").in("parent_id", ids);
  if (members.error) {
    throw new Error(`Lecture des familles d'ingrédients impossible : ${members.error.message}`);
  }
  return new Map(members.data.map((m) => [m.id, m.parent_id!]));
}
