import type { Metadata } from "next";
import Link from "next/link";
import { LegalPage, Missing } from "@/components/legal/legal-page";
import { PROVIDERS, PUBLISHER } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Politique de confidentialité",
  description:
    "Les données que Marmy conserve, pourquoi, chez qui, combien de temps, et comment exercer tes droits.",
  alternates: { canonical: "/confidentialite" },
};

function Contact() {
  return PUBLISHER.contactEmail ? (
    <a href={`mailto:${PUBLISHER.contactEmail}`}>{PUBLISHER.contactEmail}</a>
  ) : (
    <Missing>adresse e-mail</Missing>
  );
}

export default function ConfidentialitePage() {
  return (
    <LegalPage
      title="Politique de confidentialité"
      description="Ce que Marmy garde sur toi, pourquoi, et comment le récupérer ou l'effacer."
      current="/confidentialite"
    >
      <section>
        <h2>En bref</h2>
        <ul>
          <li>Marmy ne garde que ce qui sert à faire fonctionner l&apos;appli.</li>
          <li>Aucune publicité, aucune revente de données, aucun cookie de suivi.</li>
          <li>Tes données sont stockées en France (région Paris).</li>
          <li>Tu peux demander à tout moment une copie ou la suppression de tes données.</li>
        </ul>
      </section>

      <section>
        <h2>Responsable du traitement</h2>
        <p>
          {PUBLISHER.brand} (voir les <Link href="/mentions-legales">mentions légales</Link>).
          Contact pour toute question sur tes données : <Contact />.
        </p>
      </section>

      <section>
        <h2>Les données conservées</h2>
        <p>
          Sans compte, tu peux parcourir les recettes : aucune donnée personnelle n&apos;est
          conservée.
        </p>
        <p>Avec un compte :</p>
        <ul>
          <li>
            <strong>Ton compte</strong> : adresse e-mail, mot de passe (jamais conservé en clair)
            et, si tu le renseignes, un prénom ou pseudo, visible des membres de ton foyer.
          </li>
          <li>
            <strong>Ton foyer</strong> : son nom, le nombre de personnes, le budget et le temps de
            préparation que tu indiques, les régimes suivis, les aliments à éviter.
          </li>
          <li>
            <strong>Ce que tu saisis</strong> : garde-manger, menus, listes de courses, prix, plats
            cuisinés, produits créés pour ton foyer, recettes de ton foyer et leurs photos.
          </li>
          <li>
            <strong>Photos de recettes</strong> : visibles seulement par les membres de ton foyer.
            Avant l&apos;envoi, elles sont recadrées et allégées sur ton téléphone, ce qui retire
            les informations qu&apos;elles contiennent (dont la position GPS). Elles sont effacées
            avec la recette, ou avec ton compte si tu es seul dans ton foyer.
          </li>
          <li>
            <strong>Les invitations</strong> : l&apos;adresse e-mail de la personne que tu invites
            dans ton foyer, jusqu&apos;à l&apos;expiration de l&apos;invitation.
          </li>
        </ul>
        <p>
          <strong>Allergies.</strong> Une allergie que tu déclares peut renseigner sur la santé
          d&apos;un membre du foyer. Elle sert uniquement à écarter les recettes concernées,
          n&apos;est jamais partagée et tu peux la retirer à tout moment. En la renseignant, tu
          acceptes explicitement cet usage.
        </p>
        <p>
          <strong>Produits créés par les foyers.</strong> Quand un produit manque au catalogue, tu
          peux le créer pour ton foyer. Son nom peut ensuite servir à enrichir le catalogue commun,
          sans aucun lien avec ton foyer ni ton compte.
        </p>
      </section>

      <section>
        <h2>Pourquoi, et sur quelle base</h2>
        <ul>
          <li>
            Faire fonctionner ton compte et ton foyer (menus, courses, garde-manger) : exécution des{" "}
            <Link href="/cgu">conditions d&apos;utilisation</Link>.
          </li>
          <li>
            Sécuriser le service (connexion, prévention des abus, journaux techniques) : intérêt
            légitime.
          </li>
          <li>
            Mesurer l&apos;audience de façon anonyme : intérêt légitime (voir « Cookies et mesure
            d&apos;audience »).
          </li>
          <li>Tenir compte des allergies déclarées : ton consentement explicite.</li>
        </ul>
      </section>

      <section>
        <h2>Qui y a accès</h2>
        <ul>
          <li>Les membres de ton foyer, pour les données du foyer.</li>
          <li>
            {PUBLISHER.brand}, uniquement pour l&apos;assistance, la sécurité et l&apos;amélioration
            du catalogue.
          </li>
          <li>
            Nos prestataires techniques, qui traitent les données pour notre compte :{" "}
            {PROVIDERS.database.name} ({PROVIDERS.database.detail}) et {PROVIDERS.hosting.name}{" "}
            (hébergement du site et mesure d&apos;audience).
          </li>
        </ul>
        <p>
          Ces prestataires sont des sociétés situées hors de l&apos;Union européenne (États-Unis,
          Singapour). Les éventuels transferts de données sont encadrés par les clauses
          contractuelles types de la Commission européenne et, pour Vercel, par le Data Privacy
          Framework UE–États-Unis. Tes données ne sont jamais vendues ni utilisées pour de la
          publicité.
        </p>
      </section>

      <section>
        <h2>Combien de temps</h2>
        <ul>
          <li>Ton compte et ton foyer : tant que ton compte existe.</li>
          <li>Une invitation : jusqu&apos;à son expiration ou son acceptation.</li>
          <li>
            À la suppression de ton compte (Paramètres, rubrique Compte), ton e-mail, ton mot de
            passe et ton prénom sont effacés immédiatement, ainsi que les invitations à ton adresse.
            Un foyer dont tu es le seul membre est effacé avec toutes ses données ; un foyer partagé
            reste aux autres membres.
          </li>
        </ul>
      </section>

      <section>
        <h2>Cookies et mesure d&apos;audience</h2>
        <ul>
          <li>
            Un cookie de session te garde connecté. Il est indispensable au service et ne sert à
            rien d&apos;autre.
          </li>
          <li>
            Ton choix de thème (clair ou sombre) est retenu dans ton navigateur, sans être envoyé à
            Marmy.
          </li>
          <li>
            L&apos;audience est mesurée avec Vercel Web Analytics, sans cookie : des pages vues
            comptées de façon agrégée, sans identifier les visiteurs. Les adresses envoyées sont
            nettoyées (ni recherche saisie, ni lien d&apos;invitation, ni code de connexion).
          </li>
        </ul>
        <p>Aucun bandeau de consentement n&apos;est donc nécessaire.</p>
      </section>

      <section>
        <h2>Tes droits</h2>
        <p>
          Tu peux accéder à tes données, les corriger, les faire effacer, en demander une copie dans
          un format réutilisable, t&apos;opposer à un traitement ou en demander la limitation, et
          retirer ton consentement pour les allergies. La plupart des données se modifient
          directement dans l&apos;appli, et tu peux supprimer ton compte toi-même dans les
          paramètres ; pour le reste, écris à <Contact />. Une réponse t&apos;est apportée dans un
          délai d&apos;un mois.
        </p>
        <p>
          Si tu estimes que tes droits ne sont pas respectés, tu peux adresser une réclamation à la{" "}
          <a href="https://www.cnil.fr/fr/plaintes" target="_blank" rel="noreferrer">
            CNIL
          </a>
          .
        </p>
      </section>
    </LegalPage>
  );
}
