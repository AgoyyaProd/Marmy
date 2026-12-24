import type { Metadata } from "next";
import Link from "next/link";
import { LegalPage, Missing } from "@/components/legal/legal-page";
import { PROVIDERS, PUBLISHER } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Mentions légales",
  description: "Éditeur, directeur de la publication et hébergeurs du site Marmy.",
  alternates: { canonical: "/mentions-legales" },
};

function Value({ value, label }: { value: string | null; label: string }) {
  return value ? <>{value}</> : <Missing>{label}</Missing>;
}

export default function MentionsLegalesPage() {
  const p = PUBLISHER;
  return (
    <LegalPage
      title="Mentions légales"
      description="Qui édite Marmy et où le site est hébergé."
      current="/mentions-legales"
    >
      <section>
        <h2>Éditeur du site</h2>
        <p>Le site marmy.fr et l&apos;application Marmy sont édités par {p.brand}.</p>
        <ul>
          <li>
            Éditeur : <Value value={p.legalEntity} label="nom et forme juridique" />
          </li>
          <li>
            SIRET : <Value value={p.siret} label="numéro SIRET" />
          </li>
          <li>
            Adresse : <Value value={p.address} label="adresse" />
          </li>
          <li>
            Contact :{" "}
            {p.contactEmail ? (
              <a href={`mailto:${p.contactEmail}`}>{p.contactEmail}</a>
            ) : (
              <Missing>adresse e-mail</Missing>
            )}
          </li>
          <li>
            Directeur de la publication : <Value value={p.publicationDirector} label="nom" />
          </li>
        </ul>
      </section>

      <section>
        <h2>Hébergement</h2>
        <ul>
          <li>
            Site : {PROVIDERS.hosting.name}, {PROVIDERS.hosting.address} (
            <a href={PROVIDERS.hosting.url} target="_blank" rel="noreferrer">
              vercel.com
            </a>
            ).
          </li>
          <li>
            Données : {PROVIDERS.database.name}, {PROVIDERS.database.detail} (
            <a href={PROVIDERS.database.url} target="_blank" rel="noreferrer">
              supabase.com
            </a>
            ).
          </li>
        </ul>
      </section>

      <section>
        <h2>Propriété intellectuelle</h2>
        <p>
          Le nom Marmy, le logo, la charte graphique, les textes, les recettes rédigées pour le site
          et les photos sont la propriété de {p.brand}, sauf mention contraire. Toute reproduction
          sans autorisation est interdite.
        </p>
        <p>
          Les valeurs nutritionnelles proviennent de la table{" "}
          <a href="https://ciqual.anses.fr" target="_blank" rel="noreferrer">
            Ciqual 2025 de l&apos;Anses
          </a>{" "}
          (Licence Ouverte) ; pour les rares ingrédients absents de Ciqual (kimchi, gochujang), de
          la médiane des produits du commerce référencés sur{" "}
          <a href="https://world.openfoodfacts.org" target="_blank" rel="noreferrer">
            Open Food Facts
          </a>{" "}
          (licence ODbL). Les prix indicatifs proviennent d&apos;
          <a href="https://prices.openfoodfacts.org" target="_blank" rel="noreferrer">
            Open Prices, Open Food Facts
          </a>{" "}
          (licence ODbL).
        </p>
      </section>

      <section>
        <h2>Données personnelles</h2>
        <p>
          La façon dont Marmy traite tes données est décrite dans la{" "}
          <Link href="/confidentialite">politique de confidentialité</Link>.
        </p>
      </section>
    </LegalPage>
  );
}
