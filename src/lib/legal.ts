/**
 * Informations légales affichées sur les pages Mentions légales, Confidentialité et CGU.
 * Une valeur null n'est pas encore connue : jamais inventée (voir legalGaps).
 */
export const PUBLISHER = {
  /** Nom commercial sous lequel le site est édité. */
  brand: "Studio Krouin",
  /** Personne ou société éditrice, avec sa forme juridique. */
  legalEntity: "Sulian Blanchet, entrepreneur individuel (EI), nom commercial Studio Krouin" as
    string | null,
  siret: "904 708 369 00015" as string | null,
  address: "28 rue Charles de Gaulle, 35136 Saint-Jacques-de-la-Lande" as string | null,
  contactEmail: "contact@marmy.fr" as string | null,
  publicationDirector: "Sulian Blanchet" as string | null,
};

/** Date de la dernière mise à jour des textes (affichée en tête de chaque page). */
export const LEGAL_UPDATED_AT = "1er décembre 2026";

/** Hébergeurs et prestataires techniques (sources : leurs pages légales). */
export const PROVIDERS = {
  hosting: {
    name: "Vercel Inc.",
    address: "440 N Barranca Avenue #4133, Covina, CA 91723, États-Unis",
    url: "https://vercel.com",
  },
  database: {
    name: "Supabase",
    detail:
      "base de données et authentification, données stockées chez AWS, région Paris (eu-west-3)",
    url: "https://supabase.com",
  },
} as const;

/** Informations de l'éditeur encore manquantes (à compléter avant publication). */
export function legalGaps(p: typeof PUBLISHER = PUBLISHER): string[] {
  return (Object.entries(p) as [string, string | null][])
    .filter(([, v]) => v === null || v.trim() === "")
    .map(([k]) => k);
}
