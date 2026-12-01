"use client";

import { useId, useMemo, useRef, useState, useTransition } from "react";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Field } from "@/components/ui/field";
import { SelectField } from "@/components/ui/select-field";
import { searchIngredients } from "@/lib/ingredient-search";
import type {
  RecipeFormLine,
  RecipeFormValues,
  RecipeIngredientOption,
} from "@/server/modules/recipes/household";
import {
  discardRecipePhotoAction,
  saveHouseholdRecipeAction,
  uploadRecipePhotoAction,
} from "@/server/modules/recipes/household-actions";

const DISHES = [
  { value: "plat", label: "Plat" },
  { value: "salade", label: "Salade" },
  { value: "soupe", label: "Soupe" },
  { value: "dessert", label: "Dessert" },
  { value: "petit-dejeuner", label: "Petit-déjeuner" },
];

const inputClass =
  "bg-surface border-border min-h-11 w-full min-w-0 rounded-lg border px-3.5 text-base outline-none focus-visible:border-brand focus-visible:ring-brand/25 focus-visible:ring-2";

/** Photo recadrée au format des recettes (4:3), réduite et sans métadonnées (position GPS). */
async function preparePhoto(file: File): Promise<Blob> {
  const bitmap = await createImageBitmap(file);
  const W = 1200;
  const H = 900;
  const scale = Math.max(W / bitmap.width, H / bitmap.height);
  const sw = W / scale;
  const sh = H / scale;
  const canvas = document.createElement("canvas");
  canvas.width = W;
  canvas.height = H;
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new Error("canvas");
  ctx.drawImage(bitmap, (bitmap.width - sw) / 2, (bitmap.height - sh) / 2, sw, sh, 0, 0, W, H);
  bitmap.close();
  const encode = (type: string, quality: number) =>
    new Promise<Blob | null>((resolve) => canvas.toBlob(resolve, type, quality));
  // Safari ne sait pas produire du WebP : il rend alors du PNG, qu'on remplace par du JPEG.
  for (const quality of [0.82, 0.7, 0.55]) {
    let blob = await encode("image/webp", quality);
    if (!blob || blob.type !== "image/webp") blob = await encode("image/jpeg", quality);
    if (blob && blob.size <= 900_000) return blob;
  }
  throw new Error("trop lourde");
}

/** Création ou modification d'une recette du foyer. */
export function HouseholdRecipeForm({
  initial,
  isNew,
  options,
}: {
  initial: RecipeFormValues;
  isNew: boolean;
  options: readonly RecipeIngredientOption[];
}) {
  const [values, setValues] = useState<RecipeFormValues>(() => {
    const units = new Map(options.map((o) => [o.id, o.defaultUnit]));
    return {
      ...initial,
      lines: initial.lines.map((l) => ({ ...l, unit: l.unit || units.get(l.ingredientId) || "" })),
    } satisfies RecipeFormValues;
  });
  const [error, setError] = useState<string | null>(null);
  const [pending, startTransition] = useTransition();
  const byId = useMemo(() => new Map(options.map((o) => [o.id, o])), [options]);
  const set = <K extends keyof RecipeFormValues>(key: K, value: RecipeFormValues[K]) =>
    setValues((v) => ({ ...v, [key]: value }));
  const setLine = (i: number, patch: Partial<RecipeFormLine>) =>
    set(
      "lines",
      values.lines.map((l, j) => (j === i ? { ...l, ...patch } : l)),
    );
  const move = <T,>(list: T[], i: number, d: -1 | 1) => {
    const j = i + d;
    if (j < 0 || j >= list.length) return list;
    const next = [...list];
    [next[i], next[j]] = [next[j]!, next[i]!];
    return next;
  };

  const submit = () => {
    setError(null);
    if (values.lines.length === 0) return setError("Ajoute au moins un ingrédient.");
    if (values.steps.every((s) => !s.trim())) return setError("Ajoute au moins une étape.");
    startTransition(async () => {
      const result = await saveHouseholdRecipeAction(values, isNew ? null : initial.imagePath);
      if (result && !result.ok) setError(result.message);
    });
  };

  return (
    <form
      className="flex max-w-2xl flex-col gap-6"
      onSubmit={(e) => {
        e.preventDefault();
        submit();
      }}
    >
      <PhotoInput
        recipeId={values.id}
        path={values.imagePath}
        savedPath={isNew ? null : initial.imagePath}
        onChange={(p) => set("imagePath", p)}
      />
      <Field
        label="Nom de la recette"
        name="title"
        required
        minLength={3}
        maxLength={120}
        value={values.title}
        onChange={(e) => set("title", e.target.value)}
      />
      <Field
        label="En deux mots (facultatif)"
        name="description"
        maxLength={500}
        value={values.description}
        onChange={(e) => set("description", e.target.value)}
      />
      <div className="grid grid-cols-3 gap-2">
        <Field
          label="Portions"
          name="servings"
          type="number"
          min={1}
          max={20}
          required
          inputMode="numeric"
          value={values.servings}
          onChange={(e) => set("servings", Number(e.target.value))}
        />
        <Field
          label="Prépa (min)"
          name="prep"
          type="number"
          min={0}
          max={600}
          inputMode="numeric"
          value={values.prepMinutes}
          onChange={(e) => set("prepMinutes", Number(e.target.value))}
        />
        <Field
          label="Cuisson (min)"
          name="cook"
          type="number"
          min={0}
          max={1440}
          inputMode="numeric"
          value={values.cookMinutes}
          onChange={(e) => set("cookMinutes", Number(e.target.value))}
        />
      </div>
      <SelectField
        label="Type de plat"
        name="dish"
        options={DISHES}
        value={values.dish}
        onChange={(e) => set("dish", e.target.value)}
      />

      <section className="flex flex-col gap-3" aria-labelledby="ingredients-titre">
        <h2 id="ingredients-titre" className="type-section">
          Ingrédients
        </h2>
        {values.lines.length > 0 ? (
          <ul className="flex flex-col gap-2">
            {values.lines.map((l, i) => {
              const opt = byId.get(l.ingredientId);
              return (
                <li
                  key={l.ingredientId}
                  className="bg-surface border-border flex flex-col gap-3 rounded-2xl border p-3"
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-semibold">{opt?.name ?? "Ingrédient"}</span>
                    <span className="flex gap-1">
                      <IconButton
                        label={`Monter ${opt?.name ?? ""}`}
                        onClick={() => set("lines", move(values.lines, i, -1))}
                        disabled={i === 0}
                      >
                        ↑
                      </IconButton>
                      <IconButton
                        label={`Descendre ${opt?.name ?? ""}`}
                        onClick={() => set("lines", move(values.lines, i, 1))}
                        disabled={i === values.lines.length - 1}
                      >
                        ↓
                      </IconButton>
                      <IconButton
                        label={`Retirer ${opt?.name ?? ""}`}
                        onClick={() =>
                          set(
                            "lines",
                            values.lines.filter((_, j) => j !== i),
                          )
                        }
                      >
                        ✕
                      </IconButton>
                    </span>
                  </div>
                  <label className="flex items-center gap-2 text-sm">
                    <input
                      type="checkbox"
                      className="accent-brand size-4"
                      checked={l.optional}
                      onChange={(e) => setLine(i, { optional: e.target.checked })}
                    />
                    Facultatif (au goût)
                  </label>
                  <div className="grid grid-cols-2 gap-2">
                    <Field
                      label="Quantité"
                      name={`q-${i}`}
                      inputMode="decimal"
                      required={!l.optional}
                      placeholder={l.optional ? "au goût" : undefined}
                      value={l.quantity}
                      onChange={(e) => setLine(i, { quantity: e.target.value })}
                    />
                    <SelectField
                      label="Unité"
                      name={`u-${i}`}
                      options={(opt?.units ?? []).map((u) => ({ value: u.code, label: u.label }))}
                      value={l.unit || opt?.defaultUnit || ""}
                      onChange={(e) =>
                        setLine(i, { unit: e.target.value as RecipeFormLine["unit"] })
                      }
                    />
                  </div>
                  <Field
                    label="Précision (facultatif)"
                    name={`n-${i}`}
                    maxLength={120}
                    placeholder="en rondelles, râpé…"
                    value={l.note}
                    onChange={(e) => setLine(i, { note: e.target.value })}
                  />
                </li>
              );
            })}
          </ul>
        ) : null}
        <IngredientPicker
          options={options}
          exclude={new Set(values.lines.map((l) => l.ingredientId))}
          onPick={(o) =>
            set("lines", [
              ...values.lines,
              { ingredientId: o.id, quantity: "", unit: o.defaultUnit, optional: false, note: "" },
            ])
          }
        />
        <p className="text-muted text-xs">
          Ingrédients du catalogue ou produits de ton foyer. Seules les unités que le stock sait
          convertir sont proposées.
        </p>
      </section>

      <section className="flex flex-col gap-3" aria-labelledby="etapes-titre">
        <h2 id="etapes-titre" className="type-section">
          Étapes
        </h2>
        <ol className="flex flex-col gap-2">
          {values.steps.map((s, i) => (
            <li key={i} className="bg-surface border-border flex gap-3 rounded-2xl border p-3">
              <span className="bg-forest text-cream grid size-7 shrink-0 place-items-center rounded-full text-sm font-bold">
                {i + 1}
              </span>
              <div className="flex min-w-0 flex-1 flex-col gap-2">
                <textarea
                  aria-label={`Étape ${i + 1}`}
                  rows={2}
                  maxLength={1000}
                  className={`${inputClass} py-2`}
                  value={s}
                  onChange={(e) =>
                    set(
                      "steps",
                      values.steps.map((x, j) => (j === i ? e.target.value : x)),
                    )
                  }
                />
                <span className="flex gap-1 self-end">
                  <IconButton
                    label={`Monter l'étape ${i + 1}`}
                    onClick={() => set("steps", move(values.steps, i, -1))}
                    disabled={i === 0}
                  >
                    ↑
                  </IconButton>
                  <IconButton
                    label={`Descendre l'étape ${i + 1}`}
                    onClick={() => set("steps", move(values.steps, i, 1))}
                    disabled={i === values.steps.length - 1}
                  >
                    ↓
                  </IconButton>
                  <IconButton
                    label={`Retirer l'étape ${i + 1}`}
                    onClick={() =>
                      set(
                        "steps",
                        values.steps.filter((_, j) => j !== i),
                      )
                    }
                    disabled={values.steps.length === 1}
                  >
                    ✕
                  </IconButton>
                </span>
              </div>
            </li>
          ))}
        </ol>
        <Button
          type="button"
          variant="secondary"
          onClick={() => set("steps", [...values.steps, ""])}
          disabled={values.steps.length >= 30}
        >
          + Ajouter une étape
        </Button>
      </section>

      <p className="bg-leaf-soft rounded-2xl p-3 text-sm">
        Calculés automatiquement à partir des ingrédients : coût par portion, nutrition, allergènes
        et régimes compatibles.
      </p>
      {error ? <Alert tone="error">{error}</Alert> : null}
      <Button type="submit" disabled={pending}>
        {pending
          ? "Enregistrement…"
          : isNew
            ? "Enregistrer la recette"
            : "Enregistrer les modifications"}
      </Button>
    </form>
  );
}

function IconButton({
  label,
  onClick,
  disabled,
  children,
}: {
  label: string;
  onClick: () => void;
  disabled?: boolean;
  children: string;
}) {
  return (
    <button
      type="button"
      aria-label={label}
      title={label}
      onClick={onClick}
      disabled={disabled}
      className="border-border hover:bg-surface-muted grid size-9 place-items-center rounded-full border text-sm disabled:opacity-30"
    >
      {children}
    </button>
  );
}

/** Recherche d'un ingrédient à ajouter (catalogue et produits du foyer). */
function IngredientPicker({
  options,
  exclude,
  onPick,
}: {
  options: readonly RecipeIngredientOption[];
  exclude: ReadonlySet<string>;
  onPick: (o: RecipeIngredientOption) => void;
}) {
  const id = useId();
  const [q, setQ] = useState("");
  const [active, setActive] = useState(0);
  const byName = useMemo(() => new Map(options.map((o) => [o.name, o])), [options]);
  const suggestions = useMemo(
    () =>
      q.trim()
        ? searchIngredients(options, q, 20)
            .map((n) => byName.get(n)!)
            .filter((o) => o && !exclude.has(o.id))
            .slice(0, 8)
        : [],
    [q, options, byName, exclude],
  );
  const pick = (o: RecipeIngredientOption) => {
    onPick(o);
    setQ("");
    setActive(0);
  };
  return (
    <div className="relative flex flex-col gap-1.5">
      <label htmlFor={id} className="text-sm font-semibold">
        Ajouter un ingrédient
      </label>
      <input
        id={id}
        role="combobox"
        aria-expanded={suggestions.length > 0}
        aria-controls={`${id}-list`}
        aria-autocomplete="list"
        autoComplete="off"
        placeholder="Chercher : lait, ail, Torti…"
        className={inputClass}
        value={q}
        onChange={(e) => {
          setQ(e.target.value);
          setActive(0);
        }}
        onKeyDown={(e) => {
          if (!suggestions.length) return;
          if (e.key === "ArrowDown") {
            e.preventDefault();
            setActive((a) => Math.min(a + 1, suggestions.length - 1));
          } else if (e.key === "ArrowUp") {
            e.preventDefault();
            setActive((a) => Math.max(a - 1, 0));
          } else if (e.key === "Enter") {
            e.preventDefault();
            pick(suggestions[active]!);
          } else if (e.key === "Escape") setQ("");
        }}
      />
      {suggestions.length > 0 ? (
        <ul
          id={`${id}-list`}
          role="listbox"
          className="border-border bg-surface absolute top-full z-20 mt-1 max-h-64 w-full overflow-auto rounded-xl border py-1 shadow-lg"
        >
          {suggestions.map((o, i) => (
            <li
              key={o.id}
              role="option"
              aria-selected={i === active}
              onMouseDown={(e) => {
                e.preventDefault();
                pick(o);
              }}
              className={`flex cursor-pointer items-center justify-between gap-2 px-3 py-2 text-sm ${i === active ? "bg-brand-soft text-brand" : ""}`}
            >
              <span>{o.name}</span>
              {o.own ? <span className="text-muted text-xs">mon foyer</span> : null}
            </li>
          ))}
        </ul>
      ) : q.trim().length >= 2 ? (
        <p className="text-muted text-xs">
          Aucun ingrédient trouvé. Tu peux le créer pour ton foyer depuis le garde-manger.
        </p>
      ) : null}
    </div>
  );
}

/** Photo de la recette : prise sur le moment ou choisie dans la galerie. */
function PhotoInput({
  recipeId,
  path,
  savedPath,
  onChange,
}: {
  recipeId: string;
  path: string | null;
  /** Photo déjà enregistrée avec la recette (n'est supprimée qu'à l'enregistrement). */
  savedPath: string | null;
  onChange: (path: string | null) => void;
}) {
  const camera = useRef<HTMLInputElement>(null);
  const gallery = useRef<HTMLInputElement>(null);
  const [preview, setPreview] = useState<string | null>(path ? `/photos/recettes/${path}` : null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const forget = (p: string | null) => {
    if (p && p !== savedPath) void discardRecipePhotoAction(p);
  };

  const onFile = async (file: File | undefined) => {
    if (!file) return;
    setError(null);
    setBusy(true);
    try {
      const blob = await preparePhoto(file);
      const fd = new FormData();
      fd.set("recipeId", recipeId);
      fd.set("photo", blob, "photo");
      const result = await uploadRecipePhotoAction(fd);
      if (!result.ok) {
        setError(result.message);
        return;
      }
      forget(path);
      setPreview(URL.createObjectURL(blob));
      onChange(result.path);
    } catch {
      setError("Cette photo n'a pas pu être lue. Essaie une autre photo.");
    } finally {
      setBusy(false);
      if (camera.current) camera.current.value = "";
      if (gallery.current) gallery.current.value = "";
    }
  };

  return (
    <section className="flex flex-col gap-3" aria-labelledby="photo-titre">
      <h2 id="photo-titre" className="text-sm font-semibold">
        Photo (facultatif)
      </h2>
      {preview ? (
        // eslint-disable-next-line @next/next/no-img-element -- aperçu local ou photo privée du foyer
        <img
          src={preview}
          alt="Photo de la recette"
          className="aspect-[4/3] w-full rounded-2xl object-cover"
        />
      ) : null}
      <div className="flex flex-wrap gap-2">
        <Button
          type="button"
          variant="secondary"
          disabled={busy}
          onClick={() => camera.current?.click()}
        >
          Prendre une photo
        </Button>
        <Button
          type="button"
          variant="secondary"
          disabled={busy}
          onClick={() => gallery.current?.click()}
        >
          {preview ? "Changer de photo" : "Choisir dans la galerie"}
        </Button>
        {preview ? (
          <Button
            type="button"
            variant="secondary"
            disabled={busy}
            onClick={() => {
              forget(path);
              setPreview(null);
              onChange(null);
            }}
          >
            Retirer
          </Button>
        ) : null}
      </div>
      <input
        ref={camera}
        type="file"
        accept="image/*"
        capture="environment"
        hidden
        onChange={(e) => void onFile(e.target.files?.[0])}
      />
      <input
        ref={gallery}
        type="file"
        accept="image/*"
        hidden
        onChange={(e) => void onFile(e.target.files?.[0])}
      />
      {busy ? <p className="text-muted text-sm">Préparation de la photo…</p> : null}
      {error ? <Alert tone="error">{error}</Alert> : null}
      <p className="text-muted text-xs">
        Visible seulement par ton foyer. Recadrée et allégée avant l&apos;envoi, sans la position
        GPS de ton téléphone.
      </p>
    </section>
  );
}
