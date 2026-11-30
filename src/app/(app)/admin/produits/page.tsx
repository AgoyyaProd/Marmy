import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Suspense } from "react";
import { Hero } from "@/components/ui/hero";
import { PageSkeleton } from "@/components/ui/skeleton";
import { categoryLabel } from "@/lib/categories";
import { formatShortDate } from "@/lib/dates";
import { getHouseholdProductRequests } from "@/server/modules/ingredients/requests";

export const metadata: Metadata = { title: "Produits créés par les foyers" };

const DIMENSION_LABEL = { mass: "poids", volume: "volume", count: "pièce" } as const;

export default function HouseholdProductsPage() {
  return (
    <div className="flex flex-col gap-6">
      <Hero
        title="Produits créés par les foyers"
        description="Produits absents du catalogue, ajoutés par des foyers pour eux seuls, regroupés par nom, du plus demandé au moins demandé. Ce sont les candidats au catalogue commun (avec valeurs nutritionnelles et allergènes) ; une tâche hebdomadaire prépare leur ajout."
        decor="leaf"
      />
      <Suspense fallback={<PageSkeleton rows={4} />}>
        <RequestList />
      </Suspense>
    </div>
  );
}

async function RequestList() {
  const requests = await getHouseholdProductRequests();
  if (requests === null) notFound();
  if (requests.length === 0) {
    return <p className="text-muted">Aucun produit créé par un foyer pour l&apos;instant.</p>;
  }
  return (
    <ul className="border-border bg-surface divide-border divide-y rounded-2xl border">
      {requests.map((r) => (
        <li key={r.name} className="flex flex-wrap items-baseline justify-between gap-2 p-4">
          <div className="flex flex-col">
            <span className="font-semibold">{r.name}</span>
            {r.otherNames.length > 0 ? (
              <span className="text-muted text-sm">Aussi : {r.otherNames.join(", ")}</span>
            ) : null}
            <span className="text-muted text-sm">
              {r.family ? `Famille : ${r.family}` : `Rayon : ${categoryLabel(r.category)}`} · au{" "}
              {DIMENSION_LABEL[r.dimension]}
            </span>
          </div>
          <div className="flex flex-col items-end text-sm">
            <span className="font-semibold">
              {r.households} foyer{r.households > 1 ? "s" : ""}
            </span>
            <span className="text-muted">depuis le {formatShortDate(r.firstAt.slice(0, 10))}</span>
          </div>
        </li>
      ))}
    </ul>
  );
}
