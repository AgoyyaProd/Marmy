"use server";

import { refresh } from "next/cache";
import { redirect } from "next/navigation";
import { toActionError } from "@/server/errors";
import { getCurrentContext } from "@/server/modules/auth/session";
import { createSupabaseServerClient } from "@/server/supabase/server";
import { RECIPE_PHOTO_BUCKET, type RecipeFormValues } from "./household";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

export interface SaveRecipeResult {
  ok: false;
  message: string;
}

/** Nombre saisi (« 1,5 », « 200 ») → nombre, ou null si vide. */
function parseQuantity(text: string): number | null | "invalid" {
  const t = text.trim().replace(",", ".");
  if (!t) return null;
  const n = Number(t);
  return Number.isFinite(n) && n > 0 ? n : "invalid";
}

/**
 * Crée ou modifie une recette du foyer actif (migration 0109 : tout est remplacé en une
 * transaction), puis ouvre sa fiche. L'ancienne photo remplacée ou retirée est supprimée.
 */
export async function saveHouseholdRecipeAction(
  values: RecipeFormValues,
  previousImagePath: string | null,
): Promise<SaveRecipeResult> {
  const { household } = await getCurrentContext();
  if (!household) return { ok: false, message: "Aucun foyer actif." };
  if (!UUID.test(values.id)) return { ok: false, message: "Recette invalide." };

  const ingredients = [];
  for (const l of values.lines) {
    const q = parseQuantity(l.quantity);
    if (q === "invalid") return { ok: false, message: "Une quantité n'est pas un nombre valide." };
    ingredients.push({
      ingredient_id: l.ingredientId,
      quantity: q,
      unit_code: q === null ? null : l.unit || null,
      is_optional: l.optional,
      preparation_note: l.note.trim() || null,
    });
  }

  const supabase = await createSupabaseServerClient();
  const { error } = await supabase.rpc("save_household_recipe", {
    p_household_id: household.id,
    p_recipe_id: values.id,
    p_recipe: {
      title: values.title,
      description: values.description,
      dish: values.dish,
      servings: values.servings,
      prep_minutes: values.prepMinutes,
      cook_minutes: values.cookMinutes,
      rest_minutes: values.restMinutes,
      image_path: values.imagePath,
      ingredients,
      steps: values.steps.map((s) => s.trim()).filter(Boolean),
    },
  });
  if (error) return { ok: false, message: toActionError(error).message };

  if (previousImagePath && previousImagePath !== values.imagePath) {
    // Échec sans gravité : la photo orpheline reste privée au foyer.
    await supabase.storage.from(RECIPE_PHOTO_BUCKET).remove([previousImagePath]);
  }
  refresh();
  redirect(`/recipes/foyer-${values.id.replaceAll("-", "")}`);
}

/** Supprime (ou retire, si elle a déjà servi dans un menu) une recette du foyer. */
export async function deleteHouseholdRecipeAction(recipeId: string): Promise<SaveRecipeResult> {
  if (!UUID.test(recipeId)) return { ok: false, message: "Recette invalide." };
  const supabase = await createSupabaseServerClient();
  const { data, error } = await supabase.rpc("delete_household_recipe", { p_recipe_id: recipeId });
  if (error) return { ok: false, message: toActionError(error).message };
  const result = data as { status: string; image_path: string | null } | null;
  if (result?.image_path) {
    await supabase.storage.from(RECIPE_PHOTO_BUCKET).remove([result.image_path]);
  }
  refresh();
  redirect("/recipes?mes-recettes=1");
}

const MAX_PHOTO_BYTES = 2 * 1024 * 1024;

/** Signature réelle du fichier (on ne se fie pas au type annoncé par le navigateur). */
function photoKind(bytes: Uint8Array): "webp" | "jpg" | null {
  if (bytes[0] === 0xff && bytes[1] === 0xd8 && bytes[2] === 0xff) return "jpg";
  const ascii = (from: number, to: number) => String.fromCharCode(...bytes.subarray(from, to));
  if (ascii(0, 4) === "RIFF" && ascii(8, 12) === "WEBP") return "webp";
  return null;
}

/**
 * Dépose la photo (déjà recadrée et réduite par le navigateur, sans métadonnées) dans le
 * dossier du foyer. Elle n'est rattachée à la recette qu'à l'enregistrement.
 */
export async function uploadRecipePhotoAction(
  formData: FormData,
): Promise<{ ok: true; path: string } | { ok: false; message: string }> {
  const { household } = await getCurrentContext();
  if (!household) return { ok: false, message: "Aucun foyer actif." };
  const recipeId = String(formData.get("recipeId") ?? "");
  const file = formData.get("photo");
  if (!UUID.test(recipeId) || !(file instanceof Blob)) {
    return { ok: false, message: "Photo invalide." };
  }
  if (file.size === 0 || file.size > MAX_PHOTO_BYTES) {
    return { ok: false, message: "Photo trop lourde (2 Mo au plus)." };
  }
  const bytes = new Uint8Array(await file.arrayBuffer());
  const kind = photoKind(bytes);
  if (!kind) return { ok: false, message: "Format de photo non reconnu." };

  const path = `${household.id}/${recipeId}/${crypto.randomUUID()}.${kind}`;
  const supabase = await createSupabaseServerClient();
  const { error } = await supabase.storage.from(RECIPE_PHOTO_BUCKET).upload(path, bytes, {
    contentType: kind === "jpg" ? "image/jpeg" : "image/webp",
    upsert: false,
  });
  if (error) return { ok: false, message: "Envoi de la photo impossible. Réessaie." };
  return { ok: true, path };
}

/** Retire une photo envoyée mais finalement pas gardée (avant enregistrement). */
export async function discardRecipePhotoAction(path: string): Promise<void> {
  const { household } = await getCurrentContext();
  if (!household || !path.startsWith(`${household.id}/`)) return;
  const supabase = await createSupabaseServerClient();
  // Jamais la photo d'une recette enregistrée.
  const used = await supabase.from("recipes").select("id").eq("image_path", path).limit(1);
  if (used.error || used.data.length > 0) return;
  await supabase.storage.from(RECIPE_PHOTO_BUCKET).remove([path]);
}
