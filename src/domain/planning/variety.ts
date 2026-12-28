/**
 * Familles utilisées pour varier le menu : au plus MAX_PER_FAMILY plats d'une même famille de
 * féculent, de base (tortillas, pain, pâte à tarte) ou de protéine dans la semaine (pas trois
 * plats de pâtes, ni trois wraps ou trois plats de poulet).
 */
export const MAX_PER_FAMILY = 2;

const FAMILY_BY_SLUG: Record<string, string> = {
  gnocchi: "feculent:pates",
  "nouilles-riz": "feculent:pates",
  "nouilles-oeufs": "feculent:pates",
  coquillettes: "feculent:pates",
  farfalle: "feculent:pates",
  fusilli: "feculent:pates",
  linguine: "feculent:pates",
  macaronis: "feculent:pates",
  penne: "feculent:pates",
  rigatoni: "feculent:pates",
  spaghetti: "feculent:pates",
  tagliatelles: "feculent:pates",
  "raviolis-frais": "feculent:pates",
  "pomme-de-terre": "feculent:pomme-de-terre",
  "pomme-de-terre-grenaille": "feculent:pomme-de-terre",
  "patate-douce": "feculent:pomme-de-terre",
  "puree-flocons": "feculent:pomme-de-terre",
  semoule: "feculent:cereales",
  boulgour: "feculent:cereales",
  quinoa: "feculent:cereales",
  mil: "feculent:cereales",
  attieke: "feculent:cereales",
  tortilla: "base:galette",
  "tortilla-mais": "base:galette",
  injera: "base:galette",
  pain: "base:pain",
  "pain-bretzel": "base:pain",
  "pain-de-mie": "base:pain",
  "muffin-anglais": "base:pain",
  "pate-brisee": "base:tarte",
  "pate-feuilletee": "base:tarte",
  "blanc-dinde": "proteine:volaille",
  "foie-volaille": "proteine:volaille",
  lapin: "proteine:volaille",
  veau: "proteine:boeuf",
  lardon: "proteine:porc",
  jambon: "proteine:porc",
  "jambon-cru": "proteine:porc",
  saucisse: "proteine:porc",
  "saucisse-fumee": "proteine:porc",
  chorizo: "proteine:porc",
  "boudin-noir": "proteine:porc",
  "andouille-cajun": "proteine:porc",
  merguez: "proteine:merguez",
  saumon: "proteine:poisson",
  "saumon-fume": "proteine:poisson",
  cabillaud: "proteine:poisson",
  "poisson-blanc-surgele": "proteine:poisson",
  "thon-boite": "proteine:poisson",
  "sardine-boite": "proteine:poisson",
  sardine: "proteine:poisson",
  "maquereau-boite": "proteine:poisson",
  crevette: "proteine:poisson",
  moule: "proteine:poisson",
  morue: "proteine:poisson",
  encornet: "proteine:poisson",
  poulpe: "proteine:poisson",
  palourde: "proteine:poisson",
  carpe: "proteine:poisson",
  haddock: "proteine:poisson",
  bonite: "proteine:poisson",
  crabe: "proteine:poisson",
  "maquereau-fume": "proteine:poisson",
  "lentille-verte": "proteine:legumineuses",
  "lentille-corail": "proteine:legumineuses",
  "lentille-boite": "proteine:legumineuses",
  "pois-chiche": "proteine:legumineuses",
  "haricot-rouge": "proteine:legumineuses",
  "haricot-blanc": "proteine:legumineuses",
  "haricot-noir": "proteine:legumineuses",
  feve: "proteine:legumineuses",
  "haricot-azuki": "proteine:legumineuses",
  "lentille-urad": "proteine:legumineuses",
  niebe: "proteine:legumineuses",
  "pois-angole": "proteine:legumineuses",
  falafel: "proteine:legumineuses",
  tofu: "proteine:vegetale",
  "boulettes-vegetales": "proteine:vegetale",
  oeuf: "proteine:oeuf",
};

/**
 * Familles par début de slug : couvre les morceaux et variantes ajoutés au fil des lots
 * (pâtes, riz, poulet, bœuf, porc, agneau, canard…) sans avoir à les lister un à un.
 */
const FAMILY_BY_PREFIX: readonly (readonly [string, string])[] = [
  ["pates", "feculent:pates"],
  ["riz", "feculent:riz"],
  ["poulet", "proteine:volaille"],
  ["dinde", "proteine:volaille"],
  ["canard", "proteine:volaille"],
  ["boeuf", "proteine:boeuf"],
  ["veau", "proteine:boeuf"],
  ["porc", "proteine:porc"],
  ["agneau", "proteine:agneau"],
  ["chevreau", "proteine:agneau"],
];

/** Famille d'un ingrédient (null : ne compte pas pour la variété). */
export function familyOf(slug: string): string | null {
  const exact = FAMILY_BY_SLUG[slug];
  if (exact) return exact;
  for (const [prefix, family] of FAMILY_BY_PREFIX) {
    if (slug === prefix || slug.startsWith(`${prefix}-`)) return family;
  }
  return null;
}

/** Familles d'une recette, d'après les slugs de ses ingrédients obligatoires. */
export function varietyKeys(ingredientSlugs: readonly string[]): string[] {
  const keys = new Set<string>();
  for (const slug of ingredientSlugs) {
    const family = familyOf(slug);
    if (family) keys.add(family);
  }
  return [...keys].sort();
}

/** Types de plats proposés comme repas principal (ni dessert ni petit-déjeuner). */
export function isMainDish(tags: readonly string[]): boolean {
  if (tags.includes("dessert") || tags.includes("petit-dejeuner")) return false;
  return tags.some((t) => t === "plat" || t === "soupe" || t === "salade");
}
