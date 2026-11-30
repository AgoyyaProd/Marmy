"use client";

import { useActionState, useState } from "react";
import { clearOfflinePages } from "@/components/pwa/service-worker";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Field } from "@/components/ui/field";
import { deleteAccountAction, type DeleteAccountState } from "@/server/modules/auth/actions";

const idle: DeleteAccountState = { status: "idle" };

/** Suppression du compte : un premier bouton, puis une confirmation à taper. */
export function DeleteAccountForm() {
  const [open, setOpen] = useState(false);
  const [state, action, pending] = useActionState(deleteAccountAction, idle);

  if (!open) {
    return (
      <div>
        <Button
          type="button"
          variant="secondary"
          className="text-danger hover:border-danger"
          onClick={() => setOpen(true)}
        >
          Supprimer mon compte
        </Button>
      </div>
    );
  }

  return (
    <form
      action={action}
      onSubmit={() => void clearOfflinePages()}
      className="border-danger/40 bg-danger-soft flex flex-col gap-4 rounded-xl border p-4"
    >
      <div className="flex flex-col gap-2 text-sm">
        <p className="font-semibold">Supprimer définitivement ton compte ?</p>
        <ul className="ml-5 flex list-disc flex-col gap-1">
          <li>Ton e-mail, ton mot de passe et ton prénom sont effacés.</li>
          <li>
            Un foyer dont tu es le seul membre est effacé avec toutes ses données (garde-manger,
            menus, courses, prix, préférences).
          </li>
          <li>
            Un foyer partagé reste aux autres membres, avec ses données ; si tu en étais le
            propriétaire, le membre le plus ancien le devient.
          </li>
          <li>C&apos;est immédiat et sans retour possible.</li>
        </ul>
      </div>
      {state.message ? <Alert tone="error">{state.message}</Alert> : null}
      <Field
        label="Pour confirmer, tape SUPPRIMER"
        name="confirmation"
        autoComplete="off"
        autoCapitalize="characters"
        spellCheck={false}
        required
      />
      <div className="flex flex-wrap gap-2">
        <Button
          type="submit"
          disabled={pending}
          className="bg-danger! hover:bg-danger/90! text-white!"
        >
          {pending ? "Suppression…" : "Supprimer définitivement"}
        </Button>
        <Button type="button" variant="secondary" onClick={() => setOpen(false)} disabled={pending}>
          Annuler
        </Button>
      </div>
    </form>
  );
}
