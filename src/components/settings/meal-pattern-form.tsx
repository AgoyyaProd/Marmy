"use client";

import { useState, useTransition } from "react";
import { Button } from "@/components/ui/button";
import { CheckIcon } from "@/components/ui/icons";
import {
  ALL_EXTRA_SLOTS,
  EXTRA_PRESETS,
  isExtraSlot,
  type BreakfastTaste,
} from "@/domain/planning/extras";
import type { WorldCuisine } from "@/domain/planning/generate";
import { ALL_PATTERN_SLOTS, isPatternSlot, PATTERN_PRESETS } from "@/domain/planning/pattern";
import { WEEKDAY_CODES } from "@/domain/planning/schedule";
import { saveMealPatternAction } from "@/server/modules/households/actions";

const DAY_LABELS: Record<(typeof WEEKDAY_CODES)[number], string> = {
  mon: "Lundi",
  tue: "Mardi",
  wed: "Mercredi",
  thu: "Jeudi",
  fri: "Vendredi",
  sat: "Samedi",
  sun: "Dimanche",
};

const PRESETS: { id: keyof typeof PATTERN_PRESETS; label: string }[] = [
  { id: "midi_et_soir", label: "Midi et soir" },
  { id: "soir", label: "Le soir seulement" },
  { id: "semaine_soir", label: "Soir en semaine, midi et soir le week-end" },
];

const PER_COOK = [
  { n: 1, label: "1 repas", hint: "On cuisine à chaque repas." },
  { n: 2, label: "2 repas", hint: "On cuisine pour le repas et le suivant (restes)." },
  { n: 3, label: "3 repas", hint: "Cuisine en avance : un plat pour trois repas." },
];

const TASTES: { value: BreakfastTaste; label: string }[] = [
  { value: "both", label: "Sucré et salé" },
  { value: "sweet", label: "Sucré" },
  { value: "savory", label: "Salé" },
];

const WORLD: { value: WorldCuisine; label: string; hint: string }[] = [
  { value: "rare", label: "Rarement", hint: "Un plat du monde par menu, au plus." },
  { value: "some", label: "Parfois", hint: "Environ un repas sur trois." },
  { value: "often", label: "Souvent", hint: "Sans limite : tout le catalogue." },
];

const EXTRA_SHORTCUTS: { id: keyof typeof EXTRA_PRESETS; label: string }[] = [
  { id: "petit_dej_week_end", label: "Petit-déj le week-end" },
  { id: "dessert_dimanche", label: "Dessert le dimanche" },
  { id: "boisson_matin", label: "Boisson tous les matins" },
];

const COLUMNS = [
  { slot: "breakfast", label: "Petit-déj", aria: "petit-déjeuner", extra: true },
  { slot: "drink", label: "Boisson", aria: "boisson", extra: true },
  { slot: "lunch", label: "Midi", aria: "midi", extra: false },
  { slot: "dinner", label: "Soir", aria: "soir", extra: false },
  { slot: "dessert", label: "Dessert", aria: "dessert", extra: true },
] as const;

/** Les repas (midi, soir) de la sélection sont exactement ceux du raccourci. */
function sameMeals(a: ReadonlySet<string>, b: readonly string[]) {
  const meals = [...a].filter(isPatternSlot);
  return meals.length === b.length && b.every((s) => a.has(s));
}

/**
 * Semaine type du foyer : quels repas le menu prévoit, et combien de repas couvre une cuisson.
 * Les repas non cochés (cantine, restaurant…) ne reçoivent pas de plat automatiquement.
 */
export function MealPatternForm({
  householdId,
  slots,
  mealsPerCook,
  breakfastTaste = "both",
  worldCuisine = "some",
  isOwner,
}: {
  householdId: string;
  slots: string[];
  mealsPerCook: number;
  breakfastTaste?: BreakfastTaste;
  worldCuisine?: WorldCuisine;
  isOwner: boolean;
}) {
  const [world, setWorld] = useState<WorldCuisine>(worldCuisine);
  const [taste, setTaste] = useState<BreakfastTaste>(breakfastTaste);
  const [selected, setSelected] = useState<Set<string>>(() => new Set(slots));
  const [perCook, setPerCook] = useState(mealsPerCook);
  const [message, setMessage] = useState<{ ok: boolean; text: string } | null>(null);
  const [pending, start] = useTransition();
  const disabled = !isOwner || pending;
  const meals = [...selected].filter(isPatternSlot).length;
  const breakfasts = [...selected].filter((s) => s.endsWith(":breakfast")).length;
  const desserts = [...selected].filter((s) => s.endsWith(":dessert")).length;
  const drinks = [...selected].filter((s) => s.endsWith(":drink")).length;
  const cooks = Math.ceil(meals / perCook);

  function toggle(code: string) {
    const next = new Set(selected);
    if (next.has(code)) next.delete(code);
    else next.add(code);
    setSelected(next);
    setMessage(null);
  }

  function save() {
    start(async () => {
      const res = await saveMealPatternAction(
        householdId,
        [...ALL_PATTERN_SLOTS, ...ALL_EXTRA_SLOTS].filter((s) => selected.has(s)),
        perCook,
        taste,
        world,
      );
      setMessage({ ok: res.ok, text: res.message });
    });
  }

  return (
    <div className="flex flex-col gap-5">
      <p className="text-muted text-sm">
        Coche les repas que ton menu doit prévoir. Les autres (cantine, restaurant…) restent vides ;
        tu peux toujours y ajouter un plat à la main. Les colonnes Petit-déj, Boisson et Dessert
        ajoutent une recette ces jours-là ; un dessert est prévu pour tout le foyer.
      </p>

      <div className="flex flex-wrap gap-2" role="group" aria-label="Raccourcis">
        {PRESETS.map((p) => {
          const active = sameMeals(selected, PATTERN_PRESETS[p.id]);
          return (
            <button
              key={p.id}
              type="button"
              disabled={disabled}
              aria-pressed={active}
              onClick={() => {
                // Le raccourci choisit les repas ; les petits-déj et desserts cochés restent.
                setSelected(
                  new Set([...PATTERN_PRESETS[p.id], ...[...selected].filter(isExtraSlot)]),
                );
                setMessage(null);
              }}
              className={[
                "min-h-10 rounded-full border px-4 text-sm font-medium transition-colors disabled:opacity-60",
                active
                  ? "border-accent-strong bg-accent-soft text-accent-strong"
                  : "border-border-strong hover:border-accent",
              ].join(" ")}
            >
              {p.label}
            </button>
          );
        })}
        {EXTRA_SHORTCUTS.map((p) => {
          const codes = EXTRA_PRESETS[p.id];
          const active = codes.every((c) => selected.has(c));
          return (
            <button
              key={p.id}
              type="button"
              disabled={disabled}
              aria-pressed={active}
              onClick={() => {
                const next = new Set(selected);
                for (const c of codes) {
                  if (active) next.delete(c);
                  else next.add(c);
                }
                setSelected(next);
                setMessage(null);
              }}
              className={[
                "min-h-10 rounded-full border px-4 text-sm font-medium transition-colors disabled:opacity-60",
                active
                  ? "border-accent-strong bg-accent-soft text-accent-strong"
                  : "border-border-strong hover:border-accent",
              ].join(" ")}
            >
              {p.label}
            </button>
          );
        })}
      </div>

      <table className="w-full max-w-2xl border-separate border-spacing-y-1 text-sm">
        <caption className="sr-only">Repas prévus au menu, jour par jour</caption>
        <thead>
          <tr className="text-muted text-xs">
            <th scope="col" className="text-left font-semibold">
              Jour
            </th>
            {COLUMNS.map((c) => (
              <th
                key={c.slot}
                scope="col"
                className={`w-14 text-xs font-semibold sm:w-24 sm:text-sm ${c.extra ? "text-accent-strong" : ""}`}
              >
                {c.label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {WEEKDAY_CODES.map((d) => (
            <tr key={d}>
              <th scope="row" className="text-left font-medium">
                {DAY_LABELS[d]}
              </th>
              {COLUMNS.map(({ slot, aria }) => {
                const code = `${d}:${slot}`;
                const on = selected.has(code);
                return (
                  <td key={slot} className="text-center">
                    <label className="inline-flex min-h-11 min-w-11 cursor-pointer items-center justify-center">
                      <input
                        type="checkbox"
                        checked={on}
                        disabled={disabled}
                        onChange={() => toggle(code)}
                        className="peer sr-only"
                        aria-label={`${DAY_LABELS[d]} ${aria}`}
                      />
                      <span
                        aria-hidden="true"
                        className="border-border-strong peer-checked:border-accent-strong peer-checked:bg-accent-strong peer-focus-visible:ring-accent flex size-6 items-center justify-center rounded-md border-2 text-white peer-focus-visible:ring-2 peer-disabled:opacity-60"
                      >
                        {on ? <CheckIcon size={15} strokeWidth={3} /> : null}
                      </span>
                    </label>
                  </td>
                );
              })}
            </tr>
          ))}
        </tbody>
      </table>

      {breakfasts > 0 ? (
        <fieldset className="flex flex-col gap-2">
          <legend className="mb-2 text-sm font-semibold">Au petit-déjeuner…</legend>
          <div className="flex flex-wrap gap-2">
            {TASTES.map((t) => (
              <label
                key={t.value}
                className="border-border-strong has-[:checked]:border-accent-strong has-[:checked]:bg-accent-soft has-[:checked]:text-accent-strong flex min-h-10 cursor-pointer items-center rounded-full border px-4 text-sm font-medium has-[:disabled]:cursor-default has-[:focus-visible]:ring-2"
              >
                <input
                  type="radio"
                  name="breakfastTaste"
                  value={t.value}
                  checked={taste === t.value}
                  disabled={disabled}
                  onChange={() => {
                    setTaste(t.value);
                    setMessage(null);
                  }}
                  className="sr-only"
                />
                {t.label}
              </label>
            ))}
          </div>
        </fieldset>
      ) : null}

      <fieldset className="flex flex-col gap-2">
        <legend className="mb-2 text-sm font-semibold">Des recettes du monde au menu…</legend>
        <div className="grid gap-2 sm:grid-cols-3">
          {WORLD.map((o) => (
            <label
              key={o.value}
              className="border-border has-[:checked]:border-accent-strong has-[:checked]:bg-accent-soft flex cursor-pointer flex-col gap-0.5 rounded-xl border px-4 py-3 has-[:disabled]:cursor-default has-[:focus-visible]:ring-2"
            >
              <input
                type="radio"
                name="worldCuisine"
                value={o.value}
                checked={world === o.value}
                disabled={disabled}
                onChange={() => {
                  setWorld(o.value);
                  setMessage(null);
                }}
                className="sr-only"
              />
              <span className="text-sm font-semibold">{o.label}</span>
              <span className="text-muted text-xs">{o.hint}</span>
            </label>
          ))}
        </div>
      </fieldset>

      <fieldset className="flex flex-col gap-2">
        <legend className="mb-2 text-sm font-semibold">Un plat cuisiné couvre…</legend>
        <div className="grid gap-2 sm:grid-cols-3">
          {PER_COOK.map((o) => (
            <label
              key={o.n}
              className="border-border has-[:checked]:border-accent-strong has-[:checked]:bg-accent-soft flex cursor-pointer flex-col gap-0.5 rounded-xl border px-4 py-3 has-[:disabled]:cursor-default has-[:focus-visible]:ring-2"
            >
              <input
                type="radio"
                name="mealsPerCook"
                value={o.n}
                checked={perCook === o.n}
                disabled={disabled}
                onChange={() => {
                  setPerCook(o.n);
                  setMessage(null);
                }}
                className="sr-only"
              />
              <span className="text-sm font-semibold">{o.label}</span>
              <span className="text-muted text-xs">{o.hint}</span>
            </label>
          ))}
        </div>
      </fieldset>

      <p className="text-sm" aria-live="polite">
        {meals === 0 ? (
          <span className="text-danger">Coche au moins un repas.</span>
        ) : (
          <>
            <strong className="tabular-nums">{meals}</strong> repas par semaine
            {perCook > 1 ? (
              <>
                , soit <strong className="tabular-nums">{cooks}</strong> fois en cuisine
              </>
            ) : null}
            .
            {breakfasts || drinks || desserts ? (
              <>
                {" "}
                En plus,{" "}
                {[
                  breakfasts ? `${breakfasts} petit${breakfasts > 1 ? "s" : ""}-déj` : null,
                  drinks ? `${drinks} boisson${drinks > 1 ? "s" : ""}` : null,
                  desserts ? `${desserts} dessert${desserts > 1 ? "s" : ""}` : null,
                ]
                  .filter(Boolean)
                  .join(", ")
                  .replace(/, ([^,]*)$/, " et $1")}{" "}
                choisis comme les plats.
              </>
            ) : null}
          </>
        )}
      </p>

      {isOwner ? (
        <div className="flex flex-wrap items-center gap-3">
          <Button type="button" onClick={save} disabled={pending || meals === 0}>
            {pending ? "Enregistrement…" : "Enregistrer ma semaine"}
          </Button>
          {message ? (
            <p role="status" className={`text-sm ${message.ok ? "text-success" : "text-danger"}`}>
              {message.text}
            </p>
          ) : null}
        </div>
      ) : (
        <p className="text-muted text-xs">
          Seul le propriétaire du foyer peut modifier ce réglage.
        </p>
      )}
    </div>
  );
}
