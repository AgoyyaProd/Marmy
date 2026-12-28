import Link from "next/link";
import { PlanActionButton } from "@/components/planner/entry-action";
import { PickButton } from "@/components/planner/recipe-picker";
import { SideCookButton } from "@/components/planner/side-cook-button";
import { RecipeVisual } from "@/components/recipes/recipe-visual";
import { Badge } from "@/components/ui/badge";
import { iconButtonClasses } from "@/components/ui/button";
import { ClockIcon, CloseIcon, PlusIcon, SearchIcon, ShuffleIcon } from "@/components/ui/icons";
import { EXTRA_LABEL, type ExtraKind } from "@/domain/planning/extras";
import { formatCents } from "@/domain/money";
import { formatDay } from "@/lib/week";
import type { PlannerPage, PlannerSideView } from "@/server/modules/planning/queries";
import { fillExtraAction, removeSideAction } from "@/server/modules/planning/sides-actions";

/**
 * Cases petit-déj et dessert du menu (voir domain/planning/extras.ts). Une recette « à côté »
 * rattachée à un jour : « Changer » en tire une autre, « Chercher » la choisit parmi les
 * recettes du type, la croix la retire, « C'est prêt » la cuisine. Une case vide cochée dans
 * la semaine type propose « Au hasard » ou « Chercher ».
 */

const WHAT: Record<ExtraKind, string> = {
  breakfast: "un petit-déjeuner",
  drink: "une boisson",
  dessert: "un dessert",
};

export function extraAt(page: PlannerPage, day: string, kind: ExtraKind) {
  return (page.extras ?? []).find((e) => e.day === day && e.kind === kind) ?? null;
}

export function extraPlanned(page: PlannerPage, day: string, kind: ExtraKind) {
  return (page.extraSlots ?? []).includes(`${day}:${kind}`);
}

export function ExtraCell({
  page,
  day,
  kind,
  layout,
}: {
  page: PlannerPage;
  day: string;
  kind: ExtraKind;
  layout: "tile" | "row";
}) {
  const extra = extraAt(page, day, kind);
  if (extra) return <ExtraCard extra={extra} page={page} layout={layout} />;
  const planned = extraPlanned(page, day, kind);
  if (planned) {
    return (
      <div className="border-accent/60 text-accent-strong flex min-h-12 w-full items-center justify-center gap-1 rounded-xl border border-dashed text-sm font-semibold lg:flex-col">
        <PlanActionButton
          action={fillExtraAction}
          fields={{ week: page.weekStart, day, kind }}
          label={`Ajouter ${WHAT[kind]} au hasard pour ${formatDay(day)}`}
          pendingLabel="Tirage…"
          className="hover:bg-accent-soft flex min-h-11 items-center justify-center gap-1.5 rounded-lg px-2"
        >
          <ShuffleIcon size={16} />
          Au hasard
        </PlanActionButton>
        <PickButton
          target={{ mode: "extra", day, kind, label: formatDay(day), replacing: null }}
          label={`Chercher ${WHAT[kind]} pour ${formatDay(day)}`}
          className="hover:text-brand flex min-h-11 items-center justify-center gap-1.5 rounded-lg px-2"
        >
          <SearchIcon size={16} />
          Chercher
        </PickButton>
      </div>
    );
  }
  return (
    <PlanActionButton
      action={fillExtraAction}
      fields={{ week: page.weekStart, day, kind }}
      label={`Ajouter ${WHAT[kind]} au hasard pour ${formatDay(day)}`}
      pendingLabel="Tirage…"
      className="text-muted hover:text-accent-strong hover:border-border-strong focus-visible:border-border-strong flex min-h-12 w-full items-center justify-center gap-1 rounded-xl border border-transparent text-xs opacity-0 transition hover:opacity-100 focus-visible:opacity-100"
    >
      <PlusIcon size={14} />
      {EXTRA_LABEL[kind]}
    </PlanActionButton>
  );
}

function ExtraCard({
  extra,
  page,
  layout,
}: {
  extra: PlannerSideView;
  page: PlannerPage;
  layout: "tile" | "row";
}) {
  const tile = layout === "tile";
  const kind = extra.kind!;
  const change = (
    <PlanActionButton
      action={fillExtraAction}
      fields={{ week: page.weekStart, day: extra.day!, kind, exclude: extra.recipeId }}
      label={`Changer « ${extra.title} » : une autre recette au hasard`}
      pendingLabel={tile ? "Tirage…" : "…"}
      className={
        tile
          ? "bg-surface/95 text-accent-strong hover:bg-surface inline-flex min-h-9 items-center gap-1.5 rounded-full px-3 text-xs font-semibold shadow-sm backdrop-blur"
          : iconButtonClasses("text-accent-strong hover:border-accent")
      }
    >
      <ShuffleIcon size={tile ? 16 : 19} />
      {tile ? "Changer" : null}
    </PlanActionButton>
  );
  const search = (
    <PickButton
      target={{
        mode: "extra",
        day: extra.day!,
        kind,
        label: formatDay(extra.day!),
        replacing: extra.title,
      }}
      label={`Chercher une autre recette à la place de « ${extra.title} »`}
      className={
        tile
          ? "text-brand inline-flex min-h-8 items-center gap-1 self-start text-xs font-semibold hover:underline"
          : iconButtonClasses("text-brand hover:border-brand")
      }
    >
      <SearchIcon size={tile ? 13 : 19} />
      {tile ? "Chercher" : null}
    </PickButton>
  );
  const remove = (
    <form action={removeSideAction} className="contents">
      <input type="hidden" name="id" value={extra.id} />
      <button
        type="submit"
        aria-label={`Retirer « ${extra.title} »`}
        title="Retirer"
        className={
          tile
            ? "bg-surface/95 text-muted hover:text-danger inline-flex size-9 items-center justify-center rounded-full shadow-sm backdrop-blur"
            : iconButtonClasses("text-muted hover:text-danger")
        }
      >
        <CloseIcon size={tile ? 15 : 18} />
      </button>
    </form>
  );
  return (
    <article
      className={[
        "relative flex min-w-0 rounded-xl border",
        tile ? "flex-col" : "items-center gap-3 p-2",
        extra.cooked ? "bg-leaf-soft border-transparent" : "bg-surface border-border",
      ].join(" ")}
    >
      <div
        className={
          tile
            ? "relative aspect-[4/3] w-full overflow-hidden rounded-t-xl"
            : "relative size-16 shrink-0 overflow-hidden rounded-lg"
        }
      >
        <RecipeVisual slug={extra.slug ?? extra.title} title={extra.title} tags={extra.tags} />
        {tile && !extra.cooked ? (
          <div className="absolute inset-x-1.5 top-1.5 flex justify-between gap-1">
            {remove}
            {change}
          </div>
        ) : null}
      </div>
      <div className={`flex min-w-0 flex-1 flex-col gap-1 ${tile ? "p-2.5" : ""}`}>
        {extra.slug ? (
          <Link
            href={`/recipes/${extra.slug}`}
            className="line-clamp-2 text-sm leading-snug font-semibold hover:underline"
          >
            {extra.title}
          </Link>
        ) : (
          <span className="text-muted text-sm font-semibold">{extra.title}</span>
        )}
        <span className="text-muted flex flex-wrap items-center gap-x-2 gap-y-0.5 text-xs">
          {extra.totalMinutes !== null ? (
            <span className="inline-flex items-center gap-1">
              <ClockIcon size={12} /> {extra.totalMinutes} min
            </span>
          ) : null}
          <span>{extra.servings} p.</span>
          <span>
            {extra.missingNames.length ? "≥ " : "≈ "}
            {formatCents(extra.cents)}
          </span>
        </span>
        {extra.cooked ? (
          <span>
            <Badge tone="leaf">Prêt</Badge>
          </span>
        ) : extra.day! <= page.today ? (
          <SideCookButton sideId={extra.id} servings={extra.servings} formKey={page.newKey()} />
        ) : null}
        {tile && !extra.cooked ? search : null}
      </div>
      {!tile && !extra.cooked ? (
        <div className="flex shrink-0 flex-col items-center gap-1 self-center">
          {change}
          {search}
          {remove}
        </div>
      ) : null}
    </article>
  );
}
