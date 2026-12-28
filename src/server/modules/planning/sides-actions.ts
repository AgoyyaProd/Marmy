"use server";

import { refresh } from "next/cache";
import { z } from "zod";
import { todayIn } from "@/lib/dates";
import { randomInt } from "node:crypto";
import { isBreakfastTaste } from "@/domain/planning";
import { addDays, formatWeek, isMonday, mondayOf } from "@/lib/week";
import { ActionError, toActionError } from "@/server/errors";
import { getCurrentContext } from "@/server/modules/auth/session";
import { createSupabaseServerClient } from "@/server/supabase/server";
import { loadPlanningCatalog } from "./catalog";
import { fillExtraCell, setExtraCell } from "./extras";
import type { PlannerState } from "./schema";

/**
 * « À côté » : recettes préparées en plus des repas (pain, brioche, gâteau, sauce…). Elles ne
 * comptent pas dans les repas du menu ; leurs ingrédients vont sur la liste de courses.
 */

const addSchema = z.object({
  recipeId: z.uuid(),
  key: z.uuid(),
  week: z
    .string()
    .optional()
    .transform((v) => (v ? v : null))
    .refine((v) => v === null || isMonday(v)),
  servings: z
    .string()
    .optional()
    .transform((v) => (v ? Number(v) : null))
    .refine((v) => v === null || (Number.isInteger(v) && v >= 1 && v <= 40)),
});

/** Ajoute une recette « à côté » d'une semaine (la semaine en cours par défaut). */
export async function addSideAction(
  _prev: PlannerState,
  formData: FormData,
): Promise<PlannerState> {
  const { household } = await getCurrentContext();
  if (!household) return { status: "error", message: "Aucun foyer actif." };
  const parsed = addSchema.safeParse(Object.fromEntries(formData));
  if (!parsed.success) return { status: "error", message: "Formulaire expiré, recharge la page." };
  const { recipeId, key } = parsed.data;
  const today = todayIn(household.timezone);
  const week = parsed.data.week ?? mondayOf(today);
  const supabase = await createSupabaseServerClient();

  // Sans nombre de parts choisi : celui de la recette (une brioche fait 8 parts, pas 4).
  let servings = parsed.data.servings;
  if (servings === null) {
    const recipe = await supabase
      .from("recipes")
      .select("servings")
      .eq("id", recipeId)
      .eq("status", "published")
      .maybeSingle();
    if (recipe.error) return { status: "error", message: toActionError(recipe.error).message };
    if (!recipe.data) return { status: "error", message: "Recette introuvable." };
    servings = Math.min(40, Math.max(1, recipe.data.servings));
  }

  const { error } = await supabase.from("meal_plan_sides").upsert(
    {
      household_id: household.id,
      week_start: week,
      recipe_id: recipeId,
      servings,
      idempotency_key: key,
    },
    { onConflict: "household_id,idempotency_key", ignoreDuplicates: true },
  );
  if (error) return { status: "error", message: toActionError(error).message };
  refresh();
  return {
    status: "success",
    message:
      week === mondayOf(today)
        ? "Ajouté à côté des repas de la semaine."
        : `Ajouté à côté des repas (${formatWeek(week).toLowerCase()}).`,
  };
}

const servingsSchema = z.object({
  id: z.uuid(),
  servings: z.coerce.number().int().min(1).max(40),
});

/** Change le nombre de parts d'une recette « à côté » pas encore cuisinée. */
export async function updateSideServingsAction(formData: FormData): Promise<void> {
  const { household } = await getCurrentContext();
  if (!household) return;
  const parsed = servingsSchema.safeParse(Object.fromEntries(formData));
  if (!parsed.success) return;
  const supabase = await createSupabaseServerClient();
  const { error } = await supabase
    .from("meal_plan_sides")
    .update({ servings: parsed.data.servings })
    .eq("id", parsed.data.id)
    .eq("household_id", household.id);
  if (error) throw new Error(toActionError(error).message);
  refresh();
}

/** Retire une recette « à côté ». Sa cuisson éventuelle reste au journal. */
export async function removeSideAction(formData: FormData): Promise<void> {
  const { household } = await getCurrentContext();
  if (!household) return;
  const id = String(formData.get("id") ?? "");
  if (!z.uuid().safeParse(id).success) return;
  const supabase = await createSupabaseServerClient();
  const { error } = await supabase
    .from("meal_plan_sides")
    .delete()
    .eq("id", id)
    .eq("household_id", household.id);
  if (error) throw new Error(toActionError(error).message);
  refresh();
}

const extraSchema = z.object({
  week: z.string().refine(isMonday),
  day: z.iso.date(),
  kind: z.enum(["breakfast", "drink", "dessert"]),
  /** Recette de la case qu'on change : évitée si possible. */
  exclude: z
    .string()
    .optional()
    .transform((v) => (v ? v : null))
    .refine((v) => v === null || z.uuid().safeParse(v).success),
});

/**
 * Case petit-déj ou dessert du menu : une recette au hasard (« + » d'une case vide, ou
 * « Changer » : une autre que celle en place quand c'est possible).
 */
export async function fillExtraAction(
  _prev: PlannerState,
  formData: FormData,
): Promise<PlannerState> {
  const { household } = await getCurrentContext();
  if (!household) return { status: "error", message: "Aucun foyer actif." };
  const parsed = extraSchema.safeParse(Object.fromEntries(formData));
  if (!parsed.success) return { status: "error", message: "Formulaire expiré, recharge la page." };
  const { week, day, kind, exclude } = parsed.data;
  if (day < week || day > addDays(week, 6)) {
    return { status: "error", message: "Formulaire expiré, recharge la page." };
  }
  try {
    const supabase = await createSupabaseServerClient();
    const settings = await supabase
      .from("households")
      .select("max_prep_minutes, breakfast_taste")
      .eq("id", household.id)
      .single();
    if (settings.error) throw new Error(settings.error.message);
    const catalog = await loadPlanningCatalog(supabase, {
      id: household.id,
      timezone: household.timezone,
      maxPrepMinutes: settings.data.max_prep_minutes,
    });
    const done = await fillExtraCell(
      supabase,
      household.id,
      week,
      { day, kind },
      {
        catalog,
        people: household.people_count,
        seed: randomInt(2 ** 30),
        breakfastTaste: isBreakfastTaste(settings.data.breakfast_taste)
          ? settings.data.breakfast_taste
          : "both",
      },
      exclude,
    );
    if (!done) {
      return {
        status: "error",
        message:
          kind === "dessert"
            ? "Aucun dessert ne correspond à tes préférences."
            : kind === "drink"
              ? "Aucune boisson ne correspond à tes préférences."
              : "Aucun petit-déjeuner ne correspond à tes préférences.",
      };
    }
    refresh();
    return { status: "success", message: "" };
  } catch (error) {
    if (error instanceof ActionError) return { status: "error", message: error.message };
    console.error("Case petit-déj ou dessert en échec", error);
    return { status: "error", message: "Une erreur est survenue. Réessaie dans un instant." };
  }
}

const pickExtraSchema = z.object({
  week: z.string().refine(isMonday),
  day: z.iso.date(),
  kind: z.enum(["breakfast", "drink", "dessert"]),
  recipeId: z.uuid(),
});

/** Case petit-déj, boisson ou dessert : la recette choisie dans la recherche. */
export async function pickExtraAction(
  _prev: PlannerState,
  formData: FormData,
): Promise<PlannerState> {
  const { household } = await getCurrentContext();
  if (!household) return { status: "error", message: "Aucun foyer actif." };
  const parsed = pickExtraSchema.safeParse(Object.fromEntries(formData));
  if (!parsed.success) return { status: "error", message: "Formulaire expiré, recharge la page." };
  const { week, day, kind, recipeId } = parsed.data;
  if (day < week || day > addDays(week, 6)) {
    return { status: "error", message: "Formulaire expiré, recharge la page." };
  }
  try {
    const supabase = await createSupabaseServerClient();
    const done = await setExtraCell(
      supabase,
      household.id,
      week,
      { day, kind },
      recipeId,
      household.people_count,
    );
    if (!done) return { status: "error", message: "Cette recette ne va pas dans cette case." };
    refresh();
    return { status: "success", message: "" };
  } catch (error) {
    if (error instanceof ActionError) return { status: "error", message: error.message };
    console.error("Choix d'un petit-déj ou d'un dessert en échec", error);
    return { status: "error", message: "Une erreur est survenue. Réessaie dans un instant." };
  }
}
