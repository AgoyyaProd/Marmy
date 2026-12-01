"use client";

import { useState, useTransition } from "react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { deleteHouseholdRecipeAction } from "@/server/modules/recipes/household-actions";

/** Suppression d'une recette du foyer, après confirmation. */
export function DeleteRecipeButton({ recipeId }: { recipeId: string }) {
  const [confirming, setConfirming] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [pending, startTransition] = useTransition();
  if (!confirming) {
    return (
      <Button
        type="button"
        variant="secondary"
        className="text-danger"
        onClick={() => setConfirming(true)}
      >
        Supprimer
      </Button>
    );
  }
  return (
    <div className="border-danger/40 bg-danger-soft flex w-full flex-col gap-3 rounded-2xl border p-3 text-sm">
      <p>
        Supprimer cette recette pour tout le foyer ? Si elle a déjà servi dans un menu, elle reste
        visible dans l&apos;historique mais n&apos;est plus proposée.
      </p>
      {error ? <Alert tone="error">{error}</Alert> : null}
      <div className="flex flex-wrap gap-2">
        <Button
          type="button"
          disabled={pending}
          className="bg-danger! text-white!"
          onClick={() =>
            startTransition(async () => {
              const r = await deleteHouseholdRecipeAction(recipeId);
              if (r && !r.ok) setError(r.message);
            })
          }
        >
          {pending ? "Suppression…" : "Supprimer la recette"}
        </Button>
        <Button
          type="button"
          variant="secondary"
          disabled={pending}
          onClick={() => setConfirming(false)}
        >
          Annuler
        </Button>
      </div>
    </div>
  );
}
