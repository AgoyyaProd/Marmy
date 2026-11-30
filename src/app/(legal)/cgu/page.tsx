import type { Metadata } from "next";
import Link from "next/link";
import { LegalPage, Missing } from "@/components/legal/legal-page";
import { PUBLISHER } from "@/lib/legal";

export const metadata: Metadata = {
  title: "Conditions générales d'utilisation",
  description: "Les règles d'utilisation du site et de l'application Marmy.",
  alternates: { canonical: "/cgu" },
};

export default function CguPage() {
  const contact = PUBLISHER.contactEmail ? (
    <a href={`mailto:${PUBLISHER.contactEmail}`}>{PUBLISHER.contactEmail}</a>
  ) : (
    <Missing>adresse e-mail</Missing>
  );
  return (
    <LegalPage
      title="Conditions générales d'utilisation"
      description="Les règles du jeu pour utiliser Marmy."
      current="/cgu"
    >
      <section>
        <h2>1. Objet</h2>
        <p>
          Les présentes conditions encadrent l&apos;utilisation du site marmy.fr et de
          l&apos;application Marmy (le « service »), édités par {PUBLISHER.brand} (voir les{" "}
          <Link href="/mentions-legales">mentions légales</Link>). Marmy aide à choisir des
          recettes, préparer les menus de la semaine, faire les courses et suivre le garde-manger.
          Créer un compte vaut acceptation de ces conditions.
        </p>
      </section>

      <section>
        <h2>2. Accès au service</h2>
        <p>
          Le catalogue de recettes est consultable librement. Les menus, les courses et le
          garde-manger demandent un compte. Le service est aujourd&apos;hui gratuit. Si des offres
          payantes sont proposées un jour, elles feront l&apos;objet de conditions générales de
          vente distinctes, et rien ne te sera facturé sans ton accord explicite.
        </p>
      </section>

      <section>
        <h2>3. Ton compte</h2>
        <ul>
          <li>Tu fournis une adresse e-mail valide, dont tu es titulaire.</li>
          <li>
            Ton mot de passe est personnel : garde-le confidentiel. Préviens-nous sans tarder si tu
            penses qu&apos;il a été utilisé par quelqu&apos;un d&apos;autre.
          </li>
          <li>
            Tu restes responsable de ce qui est fait depuis ton compte, et de ce que tu saisis dans
            ton foyer.
          </li>
        </ul>
      </section>

      <section>
        <h2>4. Foyers et invitations</h2>
        <p>
          Un foyer peut réunir plusieurs comptes. Ses membres partagent le garde-manger, les menus
          et les courses. L&apos;invitation est un lien personnel, lié à l&apos;adresse e-mail de la
          personne invitée : partage-le seulement avec elle.
        </p>
      </section>

      <section>
        <h2>5. Informations fournies : à titre indicatif</h2>
        <ul>
          <li>
            <strong>Allergènes et régimes.</strong> Marmy écarte les recettes selon les allergies et
            régimes déclarés, à partir des ingrédients génériques des recettes. La composition
            réelle d&apos;un produit dépend de sa marque : vérifie toujours l&apos;étiquette, en
            particulier en cas d&apos;allergie. Marmy ne remplace pas l&apos;avis d&apos;un médecin
            ou d&apos;un diététicien.
          </li>
          <li>
            <strong>Valeurs nutritionnelles</strong> : calculées d&apos;après la table Ciqual de
            l&apos;Anses, pour des ingrédients génériques. Ce sont des estimations.
          </li>
          <li>
            <strong>Prix</strong> : indicatifs, issus d&apos;Open Prices ou de tes propres saisies.
            Les prix réels varient selon le magasin et la date.
          </li>
          <li>
            <strong>Recettes</strong> : temps, quantités et cuissons sont donnés à titre indicatif ;
            respecte les règles d&apos;hygiène et de cuisson des aliments.
          </li>
        </ul>
      </section>

      <section>
        <h2>6. Bon usage</h2>
        <p>Il est interdit :</p>
        <ul>
          <li>d&apos;accéder ou de tenter d&apos;accéder aux données d&apos;autres foyers ;</li>
          <li>de perturber le service (attaque, envoi massif, contournement des protections) ;</li>
          <li>
            de copier le catalogue de façon automatisée ou de le réutiliser commercialement sans
            autorisation ;
          </li>
          <li>de saisir des contenus illicites, injurieux ou portant atteinte à autrui.</li>
        </ul>
        <p>
          En cas de manquement, {PUBLISHER.brand} peut suspendre ou supprimer le compte concerné,
          après t&apos;avoir prévenu sauf urgence.
        </p>
      </section>

      <section>
        <h2>7. Propriété intellectuelle</h2>
        <p>
          Les recettes, textes, photos, logos et la charte de Marmy appartiennent à{" "}
          {PUBLISHER.brand}, sauf mention contraire. Tu peux les consulter et les utiliser pour ta
          cuisine personnelle. Les données que tu saisis restent les tiennes : tu autorises
          seulement Marmy à les utiliser pour te rendre le service. Les noms de produits que tu
          crées peuvent être repris, sans lien avec ton foyer, dans le catalogue commun.
        </p>
      </section>

      <section>
        <h2>8. Disponibilité et responsabilité</h2>
        <p>
          Marmy fait de son mieux pour que le service soit disponible et fiable, sans pouvoir le
          garantir en permanence : maintenance, panne ou incident chez un prestataire peuvent
          l&apos;interrompre. {PUBLISHER.brand} n&apos;est pas responsable des conséquences
          d&apos;une information indicative (voir l&apos;article 5) utilisée sans vérification, ni
          d&apos;une utilisation non conforme à ces conditions.
        </p>
      </section>

      <section>
        <h2>9. Fermeture du compte</h2>
        <p>
          Tu peux supprimer ton compte à tout moment dans les paramètres (rubrique Compte), ou en
          écrivant à {contact}. Ce qui est alors effacé est décrit dans la{" "}
          <Link href="/confidentialite">politique de confidentialité</Link>.
        </p>
      </section>

      <section>
        <h2>10. Modifications</h2>
        <p>
          Ces conditions peuvent évoluer. En cas de changement important, tu en seras informé dans
          l&apos;appli ou par e-mail avant son entrée en vigueur. La date de mise à jour figure en
          haut de cette page.
        </p>
      </section>

      <section>
        <h2>11. Droit applicable</h2>
        <p>
          Ces conditions sont soumises au droit français. En cas de litige, une solution amiable est
          recherchée en premier lieu ; à défaut, les tribunaux français sont compétents.
        </p>
      </section>
    </LegalPage>
  );
}
