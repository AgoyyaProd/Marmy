"use client";

import Link from "next/link";
import { useActionState } from "react";
import { Alert } from "@/components/ui/alert";
import { Button, buttonClasses } from "@/components/ui/button";
import { Field } from "@/components/ui/field";
import { IngredientInput } from "@/components/ui/ingredient-input";
import type { IngredientChoice } from "@/lib/ingredient-search";
import { SelectField } from "@/components/ui/select-field";
import { UNITS, type UnitCode } from "@/domain/units";
import { FOOD_CATEGORIES } from "@/lib/categories";
import { addPantryItemAction } from "@/server/modules/pantry/actions";
import { LOCATION_LABEL, LOCATIONS, type PantryFormState } from "@/server/modules/pantry/schema";

const initialState: PantryFormState = { status: "idle" };

const UNIT_OPTIONS = (Object.keys(UNITS) as UnitCode[]).map((code) => ({
  value: code,
  label: UNITS[code].label,
}));
const LOCATION_OPTIONS = LOCATIONS.map((value) => ({ value, label: LOCATION_LABEL[value] }));
const EXPIRY_OPTIONS = [
  { value: "use_by", label: "DLC (à consommer jusqu'au)" },
  { value: "best_before", label: "DDM (de préférence avant)" },
];

const CATEGORY_OPTIONS = [
  { value: "", label: "Choisir un rayon…" },
  ...FOOD_CATEGORIES.map((a) => ({ value: a.category, label: a.label })),
];

export function AddItemForm({
  householdId,
  choices,
  families,
  initialKey,
}: {
  householdId: string;
  choices: IngredientChoice[];
  /** Familles du catalogue proposées pour un nouveau produit (« une sorte de pâtes »). */
  families: { id: string; name: string }[];
  initialKey: string;
}) {
  const [state, action, pending] = useActionState(addPantryItemAction, initialState);
  const key = state.nextKey ?? initialKey;
  const v = state.values ?? {};
  const unknown = state.unknownIngredient;
  const familyOptions = [
    { value: "", label: "Aucune : je choisis un rayon" },
    ...families.map((f) => ({ value: f.id, label: f.name })),
  ];

  return (
    // key : un nouveau formulaire vierge après chaque ajout réussi, pour enchaîner les saisies.
    <form key={key} action={action} className="flex flex-col gap-4" noValidate>
      <input type="hidden" name="householdId" value={householdId} />
      <input type="hidden" name="idempotencyKey" value={key} />

      {state.message ? (
        <Alert tone={state.status === "success" ? "success" : "error"}>{state.message}</Alert>
      ) : null}

      <IngredientInput
        label="Ingrédient"
        name="ingredient"
        choices={choices}
        placeholder="Ex. riz, œufs, farfalle…"
        required
        defaultValue={v.ingredient}
        error={state.fieldErrors?.ingredient}
      />

      {unknown ? (
        // Produit absent du catalogue : on propose de le créer pour le foyer (0105).
        <fieldset className="border-border bg-surface-muted flex flex-col gap-3 rounded-xl border p-3">
          <legend className="px-1 text-sm font-semibold">Nouveau produit</legend>
          <p className="text-muted text-sm">
            « {unknown} » n&apos;est pas dans la liste. Tu peux l&apos;ajouter pour ton foyer : il
            ne sera visible que de vous, et nous pourrons l&apos;ajouter au catalogue commun.
            Choisis sa famille si c&apos;en est une sorte (des tortellinis sont des pâtes : les
            recettes de pâtes les accepteront), sinon son rayon.
          </p>
          <input type="hidden" name="createIngredient" value="1" />
          <SelectField
            label="C'est une sorte de…"
            name="family"
            options={familyOptions}
            defaultValue={v.family ?? ""}
            error={state.fieldErrors?.family}
          />
          <SelectField
            label="Rayon (sans famille)"
            name="category"
            options={CATEGORY_OPTIONS}
            defaultValue={v.category ?? ""}
            error={state.fieldErrors?.category}
          />
        </fieldset>
      ) : null}

      <SelectField
        label="Emplacement"
        name="location"
        options={LOCATION_OPTIONS}
        defaultValue={v.location ?? "fridge"}
        error={state.fieldErrors?.location}
      />

      <div className="grid grid-cols-[minmax(0,1fr)_minmax(0,8.5rem)] items-start gap-3">
        <Field
          label="Quantité"
          name="quantity"
          inputMode="decimal"
          placeholder="Inconnue"
          hint="Laisse vide si tu ne sais pas : le produit ne sera pas compté."
          defaultValue={v.quantity}
          error={state.fieldErrors?.quantity}
        />
        <SelectField
          label="Unité"
          name="unit"
          options={UNIT_OPTIONS}
          defaultValue={v.unit ?? "g"}
          error={state.fieldErrors?.unit}
        />
      </div>

      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
        <Field
          label="Date limite"
          name="expiresOn"
          type="date"
          defaultValue={v.expiresOn}
          error={state.fieldErrors?.expiresOn}
        />
        <SelectField
          label="Type de date"
          name="expiryKind"
          options={EXPIRY_OPTIONS}
          defaultValue={v.expiryKind ?? "use_by"}
        />
      </div>

      <label className="flex min-h-11 items-center gap-3 text-sm">
        <input
          type="checkbox"
          name="opened"
          defaultChecked={v.opened === "on"}
          className="accent-brand size-4"
        />
        Produit déjà entamé
      </label>

      <div className="flex flex-col gap-3 sm:flex-row-reverse">
        <Button type="submit" disabled={pending} className="sm:flex-1">
          {pending ? "Ajout…" : "Ajouter au garde-manger"}
        </Button>
        <Link href="/pantry" className={buttonClasses("secondary", "sm:flex-1")}>
          Terminé
        </Link>
      </div>
    </form>
  );
}
