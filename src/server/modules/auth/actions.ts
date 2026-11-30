"use server";

import { redirect } from "next/navigation";
import { publicEnv } from "@/lib/env";
import { safeRedirectPath } from "@/lib/routes";
import { createSupabaseServerClient } from "@/server/supabase/server";
import {
  magicLinkSchema,
  signInSchema,
  signUpSchema,
  toFieldErrors,
  type AuthFormState,
} from "./schema";

/** Messages volontairement génériques : ne pas révéler si un compte existe. */
const GENERIC_SIGNIN_ERROR = "E-mail ou mot de passe incorrect.";

export async function signInAction(
  _prev: AuthFormState,
  formData: FormData,
): Promise<AuthFormState> {
  const parsed = signInSchema.safeParse(Object.fromEntries(formData));
  const values = { email: String(formData.get("email") ?? "") };
  if (!parsed.success) {
    return { status: "error", fieldErrors: toFieldErrors(parsed.error), values };
  }

  const supabase = await createSupabaseServerClient();
  const { error } = await supabase.auth.signInWithPassword({
    email: parsed.data.email,
    password: parsed.data.password,
  });
  if (error) {
    const message =
      error.code === "email_not_confirmed"
        ? "Confirme d'abord ton adresse e-mail (lien reçu à l'inscription)."
        : GENERIC_SIGNIN_ERROR;
    return { status: "error", message, values };
  }

  redirect(safeRedirectPath(parsed.data.next));
}

export async function signUpAction(
  _prev: AuthFormState,
  formData: FormData,
): Promise<AuthFormState> {
  const parsed = signUpSchema.safeParse(Object.fromEntries(formData));
  const values = {
    email: String(formData.get("email") ?? ""),
    displayName: String(formData.get("displayName") ?? ""),
  };
  if (!parsed.success) {
    return { status: "error", fieldErrors: toFieldErrors(parsed.error), values };
  }

  const next = safeRedirectPath(parsed.data.next);
  const supabase = await createSupabaseServerClient();
  const { data, error } = await supabase.auth.signUp({
    email: parsed.data.email,
    password: parsed.data.password,
    options: {
      data: parsed.data.displayName ? { display_name: parsed.data.displayName } : {},
      emailRedirectTo: `${publicEnv().NEXT_PUBLIC_SITE_URL}/auth/callback?next=${encodeURIComponent(next)}`,
    },
  });
  if (error) {
    const message =
      error.code === "weak_password"
        ? "Mot de passe trop faible : 8 caractères minimum, avec lettres et chiffres."
        : "Inscription impossible pour le moment. Réessaie dans quelques instants.";
    return { status: "error", message, values };
  }

  // Confirmation d'e-mail activée : pas encore de session.
  if (!data.session) {
    return {
      status: "success",
      message: "Compte créé. Clique sur le lien reçu par e-mail pour l'activer.",
    };
  }
  redirect(next);
}

export async function magicLinkAction(
  _prev: AuthFormState,
  formData: FormData,
): Promise<AuthFormState> {
  const parsed = magicLinkSchema.safeParse(Object.fromEntries(formData));
  const values = { email: String(formData.get("email") ?? "") };
  if (!parsed.success) {
    return { status: "error", fieldErrors: toFieldErrors(parsed.error), values };
  }

  const next = safeRedirectPath(parsed.data.next);
  const supabase = await createSupabaseServerClient();
  const { error } = await supabase.auth.signInWithOtp({
    email: parsed.data.email,
    options: {
      // Pas de création de compte implicite par lien magique.
      shouldCreateUser: false,
      emailRedirectTo: `${publicEnv().NEXT_PUBLIC_SITE_URL}/auth/callback?next=${encodeURIComponent(next)}`,
    },
  });

  // Même réponse que le compte existe ou non (pas d'énumération d'adresses).
  if (error && error.status !== undefined && error.status >= 500) {
    return {
      status: "error",
      message: "Envoi impossible pour le moment. Réessaie plus tard.",
      values,
    };
  }
  return {
    status: "success",
    message: "Si un compte existe pour cette adresse, un lien de connexion vient d'être envoyé.",
  };
}

export async function signOutAction(): Promise<void> {
  const supabase = await createSupabaseServerClient();
  await supabase.auth.signOut();
  redirect("/login");
}

/** Mot à taper pour confirmer la suppression du compte. */
const DELETE_CONFIRMATION = "SUPPRIMER";

export interface DeleteAccountState {
  status: "idle" | "error";
  message?: string;
}

/**
 * Supprime le compte connecté (voir la migration 0107), puis ferme la session sur cet
 * appareil. Confirmation obligatoire : le mot SUPPRIMER, tapé en entier.
 */
export async function deleteAccountAction(
  _prev: DeleteAccountState,
  formData: FormData,
): Promise<DeleteAccountState> {
  const confirmation = String(formData.get("confirmation") ?? "").trim();
  if (confirmation.toUpperCase() !== DELETE_CONFIRMATION) {
    return { status: "error", message: `Tape ${DELETE_CONFIRMATION} pour confirmer.` };
  }
  const supabase = await createSupabaseServerClient();
  const { error } = await supabase.rpc("delete_my_account");
  if (error) {
    return {
      status: "error",
      message:
        error.code === "AP403"
          ? "Ce compte ne peut pas être supprimé depuis l'appli : écris à contact@marmy.fr."
          : "Suppression impossible pour le moment. Réessaie dans quelques instants.",
    };
  }
  // Le compte n'existe plus : on efface la session de cet appareil (cookies), sans appel réseau.
  await supabase.auth.signOut({ scope: "local" });
  redirect("/compte-supprime");
}
