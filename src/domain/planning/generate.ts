import { DomainError } from "../errors";
import { recipeSeason, seasonScore } from "@/domain/recipes/season";
import { MAX_PER_FAMILY } from "./variety";
import { FIBER_RICH_G } from "@/domain/nutrition/labels";

export { isRich } from "@/domain/nutrition/labels";

/**
 * Générateur de menu : déterministe (même demande + même graine = même menu),
 * sans IA, sans prix inventé.
 *
 * Ordre des critères :
 *  1. les candidats sont déjà compatibles avec le foyer (filtrés en amont, contrôlés en base) ;
 *  2. budget : on ne choisit un plat que s'il laisse de quoi compléter le menu dans le budget ;
 *  3. anti-gaspillage : plats qui utilisent des produits à consommer en priorité, puis le stock ;
 *  4. variété : pas deux fois la même recette, au plus 2 plats par famille de féculent/protéine,
 *     et si possible aucun plat du menu de la semaine précédente ;
 *  5. tirage pondéré (reproductible par la graine) : chaque plat a des chances proportionnelles
 *     à son poids. Les préférences (favoris, produits à finir, saison, objectifs, protéines)
 *     augmentent les chances sans rien garantir ; un plat servi il y a 2 à 6 semaines, ou
 *     écarté récemment avec « Changer », a moins de chances ; au moins un plat jamais servi
 *     (« découverte ») quand c'est possible. Les plats « pas pour nous » ne sont jamais
 *     candidats, filtrés en amont.
 */

export interface PlanCandidate {
  id: string;
  /**
   * Coût d'UNE portion en millièmes de centime, limité aux ingrédients dont le prix est connu ;
   * null si aucun ingrédient n'a de prix.
   */
  costPerServingMillicents: number | null;
  /** Ingrédients obligatoires sans prix : le coût affiché est alors un minimum. */
  missingPrices: number;
  /** Nombre d'ingrédients prioritaires du garde-manger (DLC proche, entamés) utilisés. */
  priorityUses: number;
  /**
   * Nombre de produits frais du frigo utilisés (légumes, laitages, viandes…), hors ceux déjà
   * comptés comme prioritaires : à utiliser avant le placard et le congélateur.
   */
  freshUses?: number;
  /**
   * Part des ingrédients obligatoires couverte par le stock, entre 0 et 1 (un ingrédient en
   * quantité insuffisante compte à moitié).
   */
  stockCoverage: number;
  /**
   * Identifiants des ingrédients comptés dans priorityUses et freshUses : pour couvrir le
   * garde-manger sur la semaine (un produit déjà utilisé par un autre plat du menu rapporte
   * moins, voir weekPantryScore). Absents : le plat est noté seul (pantryScore).
   */
  priorityIds?: readonly string[];
  freshIds?: readonly string[];
  varietyKeys: readonly string[];
  /** Recette marquée « on aime » par le foyer. */
  favorite?: boolean;
  /** Contient de la viande (hors poisson) : compte pour le style flexitarien. */
  hasMeat?: boolean;
  /** Nombre d'ingrédients obligatoires de type légumes, fruits ou légumineuses. */
  plantCount?: number;
  /** Contient du poisson ou des légumineuses (repère « manger mieux »). */
  fishOrPulses?: boolean;
  /** Jamais au menu du foyer (repère « découvrir »). */
  novel?: boolean;
  /** Durée totale, en minutes. */
  totalMinutes?: number;
  /** Temps de préparation (hors cuisson et attente) : c'est lui que « rapide » regarde. */
  prepMinutes?: number;
  /** Identifiants (slug) des ingrédients obligatoires, pour la saisonnalité. */
  ingredientSlugs?: readonly string[];
  /** Protéines d'une portion, en grammes ; null ou absent si le calcul n'est pas fiable. */
  proteinPerServing?: number | null;
  /** Repère « manger plus léger » (voir lightness) : 1 léger, -1 lourd, 0 entre les deux. */
  lightness?: -1 | 0 | 1;
  /** Plat riche (voir isRich) : au plus richCap(mealCount) par menu généré. */
  rich?: boolean;
  /** Recette d'une cuisine du monde (tag « monde ») : plafonnée selon worldCap. */
  world?: boolean;
  /** Fibres d'une portion, en grammes ; null ou absent si inconnues. */
  fiberPerServing?: number | null;
  /**
   * Ingrédients obligatoires vendus en paquet (ou fragiles), avec la quantité par portion
   * dans leur unité de base : pour finir un paquet entamé par un autre plat de la semaine.
   */
  packUses?: readonly PackUse[];
}

/** Quantité d'un ingrédient vendu en paquet utilisée par une portion d'un plat. */
export interface PackUse {
  ingredientId: string;
  /** Par portion, dans l'unité de base de l'ingrédient (g, ml ou pièce). */
  perServing: number;
}

/**
 * Format standard d'un produit : taille du paquet (unité de base) et nombre de jours pour le
 * finir une fois ouvert. Sans taille : produit fragile sans format (herbes fraîches).
 */
export interface PackInfo {
  size: number | null;
  keepDays: number | null;
  /** Libellé du paquet (ex. « boîte de 40 cl ») ; null sans format. */
  label?: string | null;
}

/** Fenêtre de réutilisation d'un produit fragile sans durée connue (herbes fraîches). */
export const FRESH_REUSE_DAYS = 3;

/**
 * Bonus de score pour finir un paquet entamé : du même ordre qu'un favori quand le plat
 * finit tout le reste. Cumulé sur deux ingrédients au plus.
 */
export const PACK_BONUS = 2.5;

/** Un plat déjà placé dans la semaine, pour les paquets qu'il entame. */
export interface PlacedMeal {
  candidate: PlanCandidate | undefined;
  servings: number;
  day?: string | null;
}

function daysBetween(a: string, b: string): number {
  return Math.abs(Date.parse(`${a}T00:00:00Z`) - Date.parse(`${b}T00:00:00Z`)) / 86_400_000;
}

/** Reste d'un paquet après un besoin donné (0 si les paquets tombent juste). */
export function packLeftover(need: number, size: number): number {
  if (need <= 0) return 0;
  const packs = Math.ceil(need / size - 1e-9);
  const left = packs * size - need;
  return left > size * 0.02 ? left : 0;
}

/**
 * Bonus « finir le paquet » d'un candidat placé au jour `day` avec `servings` portions, face
 * aux plats déjà placés. Pour chaque ingrédient en paquet partagé avec un plat placé dans la
 * fenêtre de conservation après ouverture : le premier des deux plats (par jour) entame le
 * paquet, le second en finit une part (au plus tout le reste). Sans format, un produit
 * fragile réutilisé dans les jours qui suivent compte pour moitié. Sans jour connu, la
 * fenêtre est supposée respectée. Fonction pure et déterministe.
 */
export function packSynergy(
  c: PlanCandidate,
  servings: number,
  day: string | null | undefined,
  placed: readonly PlacedMeal[],
  packages: ReadonlyMap<string, PackInfo>,
): number {
  const gains: number[] = [];
  for (const use of c.packUses ?? []) {
    const pack = packages.get(use.ingredientId);
    if (!pack) continue;
    const window = pack.keepDays ?? FRESH_REUSE_DAYS;
    let best = 0;
    for (const other of placed) {
      const otherUse = other.candidate?.packUses?.find((u) => u.ingredientId === use.ingredientId);
      if (!otherUse || other.candidate?.id === c.id) continue;
      if (day && other.day && daysBetween(day, other.day) > window) continue;
      if (pack.size === null) {
        best = Math.max(best, 0.5);
        continue;
      }
      const mine = use.perServing * servings;
      const theirs = otherUse.perServing * other.servings;
      // Sans jour, le plat déjà placé est supposé le premier.
      const iAmFirst = Boolean(day && other.day && day < other.day);
      const [opener, finisher] = iAmFirst ? [mine, theirs] : [theirs, mine];
      const left = packLeftover(opener, pack.size);
      if (left > 0) best = Math.max(best, Math.min(1, finisher / left));
    }
    if (best > 0) gains.push(best);
  }
  return (
    PACK_BONUS *
    gains
      .sort((a, b) => b - a)
      .slice(0, 2)
      .reduce((s, g) => s + g, 0)
  );
}

/**
 * Température du tirage : un écart de score de T × ln 2 (≈ 1,4) double les chances d'un plat.
 * Un favori (+2,5) a ainsi environ 3,5 fois plus de chances qu'un plat ordinaire.
 */
export const DRAW_TEMPERATURE = 2;

/**
 * Mémoire des menus : multiplicateur des chances d'un plat servi il y a n semaines.
 * En plus, la passe « fraîche » écarte les plats trop récents (SPACING_WEEKS, la semaine
 * précédente seulement pour un favori) tant qu'il reste d'autres choix.
 */
const HISTORY_FACTOR: Record<number, number> = {
  2: 0.15,
  3: 0.3,
  4: 0.45,
  5: 0.6,
  6: 0.75,
  7: 0.85,
  8: 0.95,
};

/** Un plat servi il y a moins de SPACING_WEEKS semaines n'est pas reproposé (sauf favori). */
export const SPACING_WEEKS = 4;

/** Plat trop récent pour la passe « fraîche » : semaine précédente, ou moins de SPACING_WEEKS
 * semaines pour un plat qui n'est pas un favori. */
export function tooRecent(
  c: Pick<PlanCandidate, "id" | "favorite">,
  recent: ReadonlySet<string>,
  history: Readonly<Record<string, number>> | undefined,
): boolean {
  if (recent.has(c.id)) return true;
  const weeks = history?.[c.id];
  return !c.favorite && weeks !== undefined && weeks <= SPACING_WEEKS;
}

/** Un plat écarté avec « Changer » ces dernières semaines a moins de chances. */
export const SKIPPED_FACTOR = 0.4;

export function historyFactor(weeksAgo: number | undefined): number {
  if (weeksAgo === undefined) return 1;
  return HISTORY_FACTOR[weeksAgo] ?? (weeksAgo < 2 ? HISTORY_FACTOR[2]! : 1);
}

/** Bonus d'un plat selon l'objectif de protéines par part (0 sans objectif ou sans calcul). */
export function proteinBonus(c: PlanCandidate, targetG: number | null | undefined): number {
  if (!targetG || c.proteinPerServing === null || c.proteinPerServing === undefined) return 0;
  if (c.proteinPerServing >= targetG) return 2;
  if (c.proteinPerServing >= 0.8 * targetG) return 1;
  return 0;
}

/** Bonus ou malus de saison d'un candidat pour le mois du menu (0 sans mois connu). */
export function candidateSeasonScore(c: PlanCandidate, month: number | undefined): number {
  if (!month || !c.ingredientSlugs) return 0;
  return seasonScore(
    recipeSeason(
      c.ingredientSlugs.map((slug) => ({ slug, optional: false })),
      month,
    ),
  );
}

export type EatingStyle = "omnivore" | "flexitarien" | "pescetarien" | "vegetarien" | "vegetalien";
export type Objective =
  | "manger_mieux"
  | "manger_leger"
  | "plus_legumes"
  | "decouvrir"
  | "moins_gaspiller"
  | "economiser"
  | "rapide";

/** Le type de recette pour le repère « manger plus léger ». */
export type LightKind = "plat" | "breakfast" | "drink" | "dessert";

/**
 * Seuils de calories par portion (kcal) : en dessous, léger ; au-dessus, lourd. Un plat léger
 * et riche en protéines (30 g ou plus) rassasie mieux : c'est lui qui passe devant.
 */
export const LIGHT_KCAL: Record<LightKind, { light: number; heavy: number }> = {
  plat: { light: 550, heavy: 700 },
  breakfast: { light: 400, heavy: 550 },
  drink: { light: 150, heavy: 250 },
  dessert: { light: 200, heavy: 350 },
};

export function lightness(kind: LightKind, kcal: number | null | undefined): -1 | 0 | 1 {
  if (kcal === null || kcal === undefined) return 0;
  const t = LIGHT_KCAL[kind];
  return kcal <= t.light ? 1 : kcal > t.heavy ? -1 : 0;
}

export interface FoodProfile {
  style?: EatingStyle;
  objectives?: readonly Objective[];
  /** Objectif de protéines par part, en grammes (null : pas d'objectif). */
  proteinTargetG?: number | null;
}

/**
 * Bonus de score selon les objectifs du foyer (règles fixes, cumulables) :
 *  - moins gaspiller : voir pantryPreference (produits à finir et stock pèsent davantage) ;
 *  - plus de légumes : + par ingrédient végétal (jusqu'à 4) ;
 *  - manger mieux : + par ingrédient végétal, + poisson ou légumineuses ;
 *  - manger plus léger : + pour un plat léger (plus s'il est riche en protéines), − pour un
 *    plat lourd (voir LIGHT_KCAL) ; un plat au calcul non fiable ne bouge pas ;
 *  - découvrir : + pour un plat jamais mis au menu ;
 *  - économiser : + pour les plats les moins chers par portion ;
 *  - rapide : + pour un plat prêt en 30 min (moins en 45 min).
 */
export function profileBonus(
  c: PlanCandidate,
  objectives: ReadonlySet<Objective>,
  maxCostPerServing: number,
): number {
  let bonus = 0;
  const plants = Math.min(c.plantCount ?? 0, 4);
  if (objectives.has("plus_legumes")) bonus += 0.6 * plants;
  if (objectives.has("manger_mieux")) bonus += 0.4 * plants + (c.fishOrPulses ? 1 : 0);
  if (objectives.has("manger_leger") && c.lightness) {
    bonus += c.lightness > 0 ? 2 + ((c.proteinPerServing ?? 0) >= 30 ? 1 : 0) : -3;
  }
  if (objectives.has("decouvrir") && c.novel) bonus += 2.5;
  if (
    objectives.has("economiser") &&
    c.costPerServingMillicents !== null &&
    maxCostPerServing > 0
  ) {
    bonus += 2 * (1 - c.costPerServingMillicents / maxCostPerServing);
  }
  const handsOn = c.prepMinutes ?? c.totalMinutes;
  if (objectives.has("rapide") && handsOn !== undefined) {
    bonus += handsOn <= 30 ? 2 : handsOn <= 45 ? 1 : 0;
  }
  return bonus;
}

/**
 * Plats riches par menu généré : un jusqu'à quatre repas, deux au-delà. Les plats gardés ou
 * choisis à la main comptent, mais ne sont jamais retirés ; une dernière passe de secours
 * lève la limite plutôt que de laisser un repas vide.
 */
export function richCap(mealCount: number): number {
  return mealCount <= 4 ? 1 : 2;
}

/** Place des cuisines du monde au menu : rarement, parfois (défaut) ou souvent (sans limite). */
export type WorldCuisine = "rare" | "some" | "often";
export const WORLD_CUISINES: readonly WorldCuisine[] = ["rare", "some", "often"];
export function isWorldCuisine(value: unknown): value is WorldCuisine {
  return typeof value === "string" && (WORLD_CUISINES as readonly string[]).includes(value);
}

/**
 * Plats du monde par menu généré : un au plus (« rare »), un tiers des repas arrondi au-dessus
 * (« some »), sans limite (« often »). Comme richCap, les plats gardés comptent et une passe
 * de secours lève la limite plutôt que de laisser un repas vide.
 */
export function worldCap(mealCount: number, pref: WorldCuisine): number {
  if (pref === "often") return Infinity;
  if (pref === "rare") return 1;
  return Math.ceil(mealCount / 3);
}

/** En dessous de cette moyenne par plat déjà placé, la semaine manque de fibres. */
export const WEEK_FIBER_TARGET_G = 6;
/** Bonus (même échelle que les préférences) d'un plat riche en fibres quand la semaine en manque. */
export const FIBER_BONUS = 1.5;

/**
 * Bonus d'un plat riche en fibres quand les plats déjà placés en apportent moins de
 * WEEK_FIBER_TARGET_G en moyenne (plats aux fibres inconnues ignorés).
 */
export function fiberNeedBonus(
  c: PlanCandidate,
  placed: readonly (PlanCandidate | undefined)[],
): number {
  if ((c.fiberPerServing ?? 0) < FIBER_RICH_G) return 0;
  const known = placed.flatMap((p) =>
    p?.fiberPerServing === null || p?.fiberPerServing === undefined ? [] : [p.fiberPerServing],
  );
  if (known.length === 0) return 0;
  const average = known.reduce((s, v) => s + v, 0) / known.length;
  return average < WEEK_FIBER_TARGET_G ? FIBER_BONUS : 0;
}

/** Flexitarien : au plus un plat sur trois avec de la viande (au moins un si demandé). */
export function flexitarianMeatCap(mealCount: number): number {
  return Math.max(1, Math.floor(mealCount / 3));
}

/** Bonus de score d'un favori : du même ordre qu'un ingrédient à consommer vite. */
export const FAVORITE_BONUS = 2.5;

/**
 * Poids du garde-manger, du plus urgent au moins urgent : à finir en priorité (entamé, DLC
 * proche), puis frais du frigo, puis couverture du stock (placard, congélateur compris).
 */
export const PRIORITY_WEIGHT = 3;
export const FRESH_WEIGHT = 1.5;
export const STOCK_WEIGHT = 2;

/** Bonus garde-manger d'un plat (jusqu'à 3 produits par niveau). */
export function pantryScore(c: PlanCandidate): number {
  return (
    PRIORITY_WEIGHT * Math.min(c.priorityUses, 3) +
    FRESH_WEIGHT * Math.min(c.freshUses ?? 0, 3) +
    STOCK_WEIGHT * c.stockCoverage
  );
}

/**
 * Plafond du bonus garde-manger dans le tirage : au-delà, le stock écrasait tout le reste (un
 * plat couvrant trois produits valait des milliers de fois un autre), et les mêmes plats autour
 * du même poulet en stock revenaient chaque semaine. Plafond relevé avec « moins gaspiller ».
 */
export const PANTRY_CAP = 6;
export const PANTRY_CAP_WASTE = 8;

/** Bonus garde-manger plafonné, à partir d'un score brut (pantryScore ou weekPantryScore). */
export function pantryPreference(raw: number, objectives: ReadonlySet<Objective>): number {
  return objectives.has("moins_gaspiller")
    ? Math.min(raw * 1.5, PANTRY_CAP_WASTE)
    : Math.min(raw, PANTRY_CAP);
}

/**
 * Un produit du garde-manger déjà utilisé par un plat du menu ne rapporte plus qu'une part de
 * son bonus : le menu préfère couvrir d'autres produits du frigo plutôt que trois plats autour
 * de la même courgette (il le reste possible, s'il n'y a pas mieux).
 */
export const REPEAT_FACTOR = 0.2;

/** Produits du garde-manger (prioritaires ou frais) utilisés par les plats déjà placés. */
export function usedPantryIds(placed: readonly (PlanCandidate | undefined)[]): Set<string> {
  const used = new Set<string>();
  for (const c of placed) {
    for (const id of c?.priorityIds ?? []) used.add(id);
    for (const id of c?.freshIds ?? []) used.add(id);
  }
  return used;
}

/** pantryScore tenant compte des produits déjà utilisés par les autres plats du menu. */
export function weekPantryScore(c: PlanCandidate, used: ReadonlySet<string>): number {
  if (!c.priorityIds && !c.freshIds) return pantryScore(c);
  const effective = (ids: readonly string[] | undefined) =>
    (ids ?? []).reduce((sum, id) => sum + (used.has(id) ? REPEAT_FACTOR : 1), 0);
  return (
    PRIORITY_WEIGHT * Math.min(effective(c.priorityIds), 3) +
    FRESH_WEIGHT * Math.min(effective(c.freshIds), 3) +
    STOCK_WEIGHT * c.stockCoverage
  );
}

/** Découvertes (plats jamais servis) visées par menu, selon le nombre de repas à remplir. */
export function novelTarget(slotsToFill: number): number {
  return slotsToFill >= 5 ? 2 : slotsToFill >= 2 ? 1 : 0;
}

export interface PlanRequest {
  mealCount: number;
  people: number;
  budgetCents: number | null;
  /** Plats gardés (verrouillés) : ils comptent dans le nombre de repas et le budget. */
  locked: readonly { recipeId: string; servings: number; day?: string | null }[];
  /** Formats standards des produits vendus en paquet, par ingrédient. */
  packages?: ReadonlyMap<string, PackInfo>;
  /**
   * Jour prévu de chaque nouveau plat, dans l'ordre où ils sont choisis (null : sans jour) :
   * sert à respecter la conservation après ouverture des paquets entamés.
   */
  slotDays?: readonly (string | null)[];
  /** Recettes à ne pas proposer (ex. retirées par l'utilisateur). */
  excludeRecipeIds?: readonly string[];
  /** Recettes du menu de la semaine précédente : évitées tant qu'il reste d'autres choix. */
  recentRecipeIds?: readonly string[];
  /** Semaines écoulées depuis le dernier menu de chaque recette (2 à 6 : moins de chances). */
  history?: Readonly<Record<string, number>>;
  /** Recettes écartées récemment avec « Changer » : moins de chances. */
  skippedRecipeIds?: readonly string[];
  /** Style et objectifs du foyer (préférences douces). */
  profile?: FoodProfile;
  /** Mois du menu (1 à 12) : les plats de saison sont favorisés, ceux hors saison écartés. */
  month?: number;
  /** Place des cuisines du monde (défaut : « some »). */
  worldCuisine?: WorldCuisine;
  seed: number;
}

export type MealSlot = "lunch" | "dinner";

export interface PlanEntry {
  recipeId: string;
  servings: number;
  locked: boolean;
  /** Jour du repas (AAAA-MM-JJ, dans la semaine du menu) ; absent = pas encore placé. */
  day?: string | null;
  /** Midi ou soir ; présent si et seulement si `day` l'est. */
  slot?: MealSlot | null;
  /**
   * Reste d'un plat cuisiné en double plus tôt dans la semaine : ne compte ni dans les
   * courses ni dans le coût, et ne se cuisine pas.
   */
  leftover?: boolean;
}

export interface PlanResult {
  entries: PlanEntry[];
  /** Coût des plats chiffrés, en millièmes de centime. */
  knownMillicents: number;
  /** Nombre de plats dont le coût est incomplet (au moins un ingrédient sans prix). */
  unpricedEntries: number;
  status: "ok" | "over_budget" | "not_enough_recipes";
}

/** Générateur pseudo-aléatoire reproductible (mulberry32). */
export function seededRandom(seed: number): () => number {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function entryCost(c: PlanCandidate | undefined, servings: number): number | null {
  return c && c.costPerServingMillicents !== null ? c.costPerServingMillicents * servings : null;
}

function familyCounts(ids: readonly string[], byId: ReadonlyMap<string, PlanCandidate>) {
  const counts = new Map<string, number>();
  for (const id of ids) {
    for (const key of byId.get(id)?.varietyKeys ?? []) counts.set(key, (counts.get(key) ?? 0) + 1);
  }
  return counts;
}

function respectsVariety(c: PlanCandidate, counts: ReadonlyMap<string, number>): boolean {
  return c.varietyKeys.every((k) => (counts.get(k) ?? 0) < MAX_PER_FAMILY);
}

/**
 * Poids de tirage de chaque candidat : exp(préférences / T) × mémoire des menus × plats
 * écartés. Toujours strictement positif : aucun plat compatible n'est impossible.
 */
export function drawWeights(
  candidates: readonly PlanCandidate[],
  req: Pick<PlanRequest, "profile" | "month" | "history" | "skippedRecipeIds">,
): Map<string, number> {
  const objectives = new Set(req.profile?.objectives ?? []);
  const maxCost = Math.max(0, ...candidates.map((c) => c.costPerServingMillicents ?? 0));
  const skipped = new Set(req.skippedRecipeIds ?? []);
  const target = req.profile?.proteinTargetG ?? null;
  return new Map(
    candidates.map((c) => {
      const preference =
        pantryPreference(pantryScore(c), objectives) +
        (c.favorite ? FAVORITE_BONUS : 0) +
        profileBonus(c, objectives, maxCost) +
        candidateSeasonScore(c, req.month) +
        proteinBonus(c, target);
      const memory = historyFactor(req.history?.[c.id]) * (skipped.has(c.id) ? SKIPPED_FACTOR : 1);
      return [c.id, Math.exp(preference / DRAW_TEMPERATURE) * memory];
    }),
  );
}

export function generatePlan(candidates: readonly PlanCandidate[], req: PlanRequest): PlanResult {
  if (!Number.isInteger(req.mealCount) || req.mealCount < 1 || req.mealCount > 21) {
    throw new DomainError("INVALID_PLAN", "Entre 1 et 21 repas par semaine.");
  }
  if (!Number.isInteger(req.people) || req.people < 1 || req.people > 20) {
    throw new DomainError("INVALID_PLAN", "Entre 1 et 20 personnes.");
  }
  if (req.locked.length > req.mealCount) {
    throw new DomainError("INVALID_PLAN", "Plus de plats gardés que de repas demandés.");
  }

  const byId = new Map(candidates.map((c) => [c.id, c]));
  const weight = drawWeights(candidates, req);
  // Tirage pondéré sans remise (astuce de Gumbel) : clé = log(poids) + bruit de Gumbel ; trier
  // par clé revient à tirer les plats un à un, chacun avec une chance proportionnelle à son
  // poids. Bruit tiré dans l'ordre stable des identifiants : le résultat ne dépend que de la
  // graine, pas de l'ordre reçu.
  const random = seededRandom(req.seed);
  const key = new Map(
    [...candidates]
      .sort((a, b) => a.id.localeCompare(b.id))
      .map((c) => {
        const u = Math.min(Math.max(random(), 1e-12), 1 - 1e-12);
        return [c.id, Math.log(weight.get(c.id) ?? 1) - Math.log(-Math.log(u))];
      }),
  );
  const score = (c: PlanCandidate) => key.get(c.id) ?? 0;
  const recent = new Set(req.recentRecipeIds ?? []);
  const objectives = new Set(req.profile?.objectives ?? []);
  const flexi = req.profile?.style === "flexitarien";
  const packages = req.packages ?? new Map<string, PackInfo>();
  const meatCap = flexitarianMeatCap(req.mealCount);
  const maxRich = richCap(req.mealCount);
  const maxWorld = worldCap(req.mealCount, req.worldCuisine ?? "some");

  const entries: PlanEntry[] = req.locked.map((l) => ({
    recipeId: l.recipeId,
    servings: l.servings,
    locked: true,
  }));
  const taken = new Set(entries.map((e) => e.recipeId));
  const excluded = new Set(req.excludeRecipeIds ?? []);
  const budget = req.budgetCents === null ? null : req.budgetCents * 1000;

  let spent = 0;
  for (const e of entries) spent += entryCost(byId.get(e.recipeId), e.servings) ?? 0;

  const pool = candidates
    .filter((c) => !taken.has(c.id) && !excluded.has(c.id))
    .sort((a, b) => score(b) - score(a) || a.id.localeCompare(b.id));
  // Découvertes : des plats jamais servis parmi les nouveaux plats (deux à partir de cinq repas
  // à remplir, sinon un), s'il y en a qui conviennent.
  let novelLeft = pool.some((c) => c.novel)
    ? Math.max(
        0,
        novelTarget(req.mealCount - entries.length) -
          entries.filter((e) => byId.get(e.recipeId)?.novel).length,
      )
    : 0;

  const costFor = (c: PlanCandidate) => entryCost(c, req.people);
  // Un plat est abordable s'il laisse de quoi compléter avec les plats chiffrés les moins chers
  // encore disponibles (sans budget : toujours).
  const affordable = (c: PlanCandidate, filled: number, among: readonly PlanCandidate[]) => {
    if (budget === null) return true;
    const cost = costFor(c);
    if (cost === null) return false;
    const slotsAfter = req.mealCount - filled - 1;
    const others = among
      .filter((o) => o.id !== c.id)
      .map(costFor)
      .filter((v): v is number => v !== null)
      .sort((a, b) => a - b)
      .slice(0, Math.max(0, slotsAfter));
    return spent + cost + others.reduce((s, v) => s + v, 0) <= budget;
  };

  // Passes successives, du plus exigeant au plus souple : on relâche d'abord la nouveauté
  // (plats récents), puis la variété ; avec un budget, un plat sans prix n'arrive qu'en dernier
  // (le budget prime sur la variété).
  const passes =
    budget === null
      ? [
          { fresh: true, variety: true, pricedOnly: false },
          { fresh: false, variety: true, pricedOnly: false },
          { fresh: false, variety: false, pricedOnly: false },
        ]
      : [
          { fresh: true, variety: true, pricedOnly: true },
          { fresh: false, variety: true, pricedOnly: true },
          { fresh: false, variety: false, pricedOnly: true },
          { fresh: false, variety: false, pricedOnly: false },
        ];
  // Flexitarien : la limite de plats avec viande tient dans toutes les passes sauf une
  // dernière passe de secours (mieux vaut un plat de viande qu'un repas vide). Même chose
  // pour la limite de plats riches (richCap), pour tous les foyers.
  const allPasses = [
    ...passes.map((p) => ({ ...p, meatCap: flexi, richCap: true, worldCap: true })),
    {
      fresh: false,
      variety: false,
      pricedOnly: false,
      meatCap: false,
      richCap: false,
      worldCap: false,
    },
  ];
  for (const pass of allPasses) {
    while (entries.length < req.mealCount) {
      const counts = familyCounts(
        entries.map((e) => e.recipeId),
        byId,
      );
      const meatCount = entries.filter((e) => byId.get(e.recipeId)?.hasMeat).length;
      const richCount = entries.filter((e) => byId.get(e.recipeId)?.rich).length;
      const worldCount = entries.filter((e) => byId.get(e.recipeId)?.world).length;
      const available = pool.filter(
        (c) =>
          !taken.has(c.id) &&
          (!pass.meatCap || !c.hasMeat || meatCount < meatCap) &&
          (!pass.richCap || !c.rich || richCount < maxRich) &&
          (!pass.worldCap || !c.world || worldCount < maxWorld) &&
          (!pass.fresh || !tooRecent(c, recent, req.history)) &&
          (!pass.variety || respectsVariety(c, counts)) &&
          (!pass.pricedOnly || c.costPerServingMillicents !== null),
      );
      if (available.length === 0) break;
      // Garde-manger sur la semaine : un produit déjà utilisé par un plat placé rapporte moins
      // (weekPantryScore). Paquets entamés : un plat qui finit le reste d'un plat déjà placé
      // (dans sa durée de conservation après ouverture) gagne des chances. Les deux s'ajoutent
      // au log du poids.
      const placedCandidates = entries.map((e) => byId.get(e.recipeId));
      const used = usedPantryIds(placedCandidates);
      // Fibres : quand les plats placés en manquent, un plat riche en fibres gagne des chances.
      const fiberNeed = new Map(
        available.map((c) => [c.id, fiberNeedBonus(c, placedCandidates) / DRAW_TEMPERATURE]),
      );
      const anyFiberNeed = [...fiberNeed.values()].some((v) => v > 0);
      if (packages.size > 0 || used.size > 0 || anyFiberNeed) {
        const day = req.slotDays?.[entries.length - req.locked.length] ?? null;
        const placed: PlacedMeal[] = entries.map((e, i) => ({
          candidate: byId.get(e.recipeId),
          servings: e.servings,
          day: i < req.locked.length ? req.locked[i]!.day : req.slotDays?.[i - req.locked.length],
        }));
        const adjusted = new Map(
          available.map((c) => [
            c.id,
            score(c) +
              (pantryPreference(weekPantryScore(c, used), objectives) -
                pantryPreference(pantryScore(c), objectives)) /
                DRAW_TEMPERATURE +
              (packages.size > 0
                ? packSynergy(c, req.people, day, placed, packages) / DRAW_TEMPERATURE
                : 0) +
              fiberNeed.get(c.id)!,
          ]),
        );
        available.sort(
          (a, b) => adjusted.get(b.id)! - adjusted.get(a.id)! || a.id.localeCompare(b.id),
        );
      }

      let pick: PlanCandidate | undefined;
      if (novelLeft > 0) {
        novelLeft -= 1;
        pick = available.find((c) => c.novel && affordable(c, entries.length, available));
      }
      if (pick) {
        // Découverte retenue ci-dessus.
      } else if (budget === null) {
        pick = available[0];
      } else {
        pick = available.find((c) => affordable(c, entries.length, available));
        // Sinon : le moins cher des plats chiffrés, puis seulement un plat non chiffré.
        pick ??= available
          .filter((c) => costFor(c) !== null)
          .sort((a, b) => costFor(a)! - costFor(b)! || a.id.localeCompare(b.id))[0];
        pick ??= available[0];
      }
      if (!pick) break;

      taken.add(pick.id);
      entries.push({ recipeId: pick.id, servings: req.people, locked: false });
      spent += costFor(pick) ?? 0;
    }
  }

  return summarize(entries, byId, req, budget);
}

function summarize(
  entries: PlanEntry[],
  byId: ReadonlyMap<string, PlanCandidate>,
  req: PlanRequest,
  budget: number | null,
): PlanResult {
  let known = 0;
  let unpriced = 0;
  for (const e of entries) {
    const c = byId.get(e.recipeId);
    const cost = entryCost(c, e.servings);
    if (cost === null || !c || c.missingPrices > 0) unpriced += 1;
    if (cost !== null) known += cost;
  }
  const status =
    entries.length < req.mealCount
      ? "not_enough_recipes"
      : budget !== null && known > budget
        ? "over_budget"
        : "ok";
  return { entries, knownMillicents: known, unpricedEntries: unpriced, status };
}

/**
 * Plats de remplacement pour la position `index` : compatibles (candidats), absents du menu,
 * respectant la variété, en privilégiant ceux qui tiennent dans le budget.
 */
export function suggestReplacements(
  candidates: readonly PlanCandidate[],
  entries: readonly PlanEntry[],
  index: number,
  {
    people,
    budgetCents,
    seed,
    limit = 3,
    recentRecipeIds = [],
    profile,
    month,
  }: {
    people: number;
    budgetCents: number | null;
    seed: number;
    limit?: number;
    recentRecipeIds?: readonly string[];
    profile?: FoodProfile;
    month?: number;
  },
): string[] {
  const current = entries[index];
  if (!current) throw new DomainError("INVALID_PLAN", "Plat introuvable dans le menu.");
  const byId = new Map(candidates.map((c) => [c.id, c]));
  const others = entries.filter((_, i) => i !== index);
  const counts = familyCounts(
    others.map((e) => e.recipeId),
    byId,
  );
  const inPlan = new Set(entries.map((e) => e.recipeId));
  const random = seededRandom(seed + index * 7919);
  const jitter = new Map(
    [...candidates].sort((a, b) => a.id.localeCompare(b.id)).map((c) => [c.id, random()]),
  );

  let othersCost = 0;
  for (const e of others) othersCost += entryCost(byId.get(e.recipeId), e.servings) ?? 0;
  const budget = budgetCents === null ? null : budgetCents * 1000;
  const fits = (c: PlanCandidate) => {
    if (budget === null) return true;
    const cost = entryCost(c, people);
    return cost !== null && othersCost + cost <= budget;
  };
  const recent = new Set(recentRecipeIds);
  const objectives = new Set(profile?.objectives ?? []);
  const maxCost = Math.max(0, ...candidates.map((c) => c.costPerServingMillicents ?? 0));
  const score = (c: PlanCandidate) =>
    (fits(c) ? 100 : 0) +
    profileBonus(c, objectives, maxCost) +
    (recent.has(c.id) ? 0 : 20) +
    pantryScore(c) +
    (c.favorite ? FAVORITE_BONUS : 0) +
    candidateSeasonScore(c, month) +
    1.5 * (jitter.get(c.id) ?? 0);

  return candidates
    .filter((c) => !inPlan.has(c.id) && respectsVariety(c, counts))
    .sort((a, b) => score(b) - score(a) || a.id.localeCompare(b.id))
    .slice(0, limit)
    .map((c) => c.id);
}

/**
 * « Changer » : tire au hasard UN plat de remplacement compatible avec le foyer (les
 * candidats sont déjà filtrés : allergies, régimes, matériel, temps, « pas pour nous »).
 *
 * On évite les plats déjà au menu, ceux écartés pendant cette session (`rejected`) et ceux
 * qui casseraient la variété. Parmi eux, on préfère ceux qui tiennent dans le budget, n'ont
 * pas été servis récemment et sont de saison, s'il y en a assez pour que le tirage reste
 * varié ; sinon on élargit. Quand tout a été écarté, on repart de zéro (en évitant au moins
 * le plat actuel). Renvoie null s'il n'existe aucune autre recette compatible.
 * `random` est injectable pour les tests (Math.random par défaut).
 */
export function randomReplacement(
  candidates: readonly PlanCandidate[],
  entries: readonly PlanEntry[],
  index: number,
  {
    people,
    budgetCents,
    recentRecipeIds = [],
    rejected = [],
    month,
    profile,
    history,
    skippedRecipeIds,
    packages,
    worldCuisine = "some",
    random = Math.random,
  }: {
    people: number;
    budgetCents: number | null;
    recentRecipeIds?: readonly string[];
    rejected?: readonly string[];
    month?: number;
    /** Préférences, mémoire des menus et plats écartés : pondèrent le tirage. */
    profile?: FoodProfile;
    history?: Readonly<Record<string, number>>;
    skippedRecipeIds?: readonly string[];
    /** Formats standards : un plat qui finit un paquet entamé par le menu a plus de chances. */
    packages?: ReadonlyMap<string, PackInfo>;
    /** Place des cuisines du monde : limite atteinte, on tire d'abord hors du monde. */
    worldCuisine?: WorldCuisine;
    random?: () => number;
  },
): string | null {
  const current = entries[index];
  if (!current) throw new DomainError("INVALID_PLAN", "Plat introuvable dans le menu.");
  const byId = new Map(candidates.map((c) => [c.id, c]));
  // Les restes du plat remplacé partent avec lui : ils ne comptent ni pour la variété ni
  // pour le budget.
  const others = entries.filter((e, i) => i !== index && e.recipeId !== current.recipeId);
  const counts = familyCounts(
    others.filter((e) => !e.leftover).map((e) => e.recipeId),
    byId,
  );
  const inPlan = new Set(entries.map((e) => e.recipeId));
  const skipped = new Set(rejected);
  const recent = new Set(recentRecipeIds);

  let othersCost = 0;
  for (const e of others)
    if (!e.leftover) othersCost += entryCost(byId.get(e.recipeId), e.servings) ?? 0;
  const budget = budgetCents === null ? null : budgetCents * 1000;
  const fits = (c: PlanCandidate) => {
    if (budget === null) return true;
    const cost = entryCost(c, people);
    return cost !== null && othersCost + cost <= budget;
  };

  // Cuisines du monde : si les autres plats cuisinés atteignent déjà la limite du foyer, un
  // plat du monde ne sort que faute d'autre choix (dernier palier).
  const cooking = entries.filter((e) => !e.leftover);
  const worldPlaced = others.filter((e) => !e.leftover && byId.get(e.recipeId)?.world).length;
  const worldFull = worldPlaced >= worldCap(cooking.length, worldCuisine);
  const all = candidates.filter((c) => !inPlan.has(c.id) && !skipped.has(c.id));
  const fresh = worldFull ? all.filter((c) => !c.world) : all;
  const tiers = [
    fresh.filter(
      (c) =>
        respectsVariety(c, counts) &&
        fits(c) &&
        !tooRecent(c, recent, history) &&
        candidateSeasonScore(c, month) >= 0,
    ),
    fresh.filter((c) => respectsVariety(c, counts) && fits(c)),
    fresh.filter((c) => respectsVariety(c, counts)),
    fresh,
  ];
  // Un palier trop petit rendrait le tirage répétitif : on en veut au moins 3 si possible.
  // Quand tout a été écarté, on repart de la liste complète, sans le plat actuel.
  const pool =
    tiers.find((t) => t.length >= 3) ??
    tiers.find((t) => t.length > 0) ??
    (all.length > 0 ? all : candidates.filter((c) => !inPlan.has(c.id)));
  if (pool.length === 0) return null;
  // Tirage pondéré : à poids égaux, chaque plat a la même chance.
  const sorted = [...pool].sort((a, b) => a.id.localeCompare(b.id));
  const weights = drawWeights(sorted, { profile, month, history, skippedRecipeIds });
  // Garde-manger sur la semaine : les produits déjà utilisés par les autres plats rapportent
  // moins au remplaçant.
  const used = usedPantryIds(others.filter((e) => !e.leftover).map((e) => byId.get(e.recipeId)));
  if (used.size > 0) {
    const objectives = new Set(profile?.objectives ?? []);
    for (const c of sorted) {
      const delta =
        pantryPreference(weekPantryScore(c, used), objectives) -
        pantryPreference(pantryScore(c), objectives);
      if (delta !== 0) weights.set(c.id, weights.get(c.id)! * Math.exp(delta / DRAW_TEMPERATURE));
    }
  }
  if (packages && packages.size > 0) {
    const placed: PlacedMeal[] = others
      .filter((e) => !e.leftover)
      .map((e) => ({ candidate: byId.get(e.recipeId), servings: e.servings, day: e.day }));
    for (const c of sorted) {
      const bonus = packSynergy(c, people, current.day, placed, packages);
      if (bonus > 0) weights.set(c.id, weights.get(c.id)! * Math.exp(bonus / DRAW_TEMPERATURE));
    }
  }
  const total = sorted.reduce((s, c) => s + weights.get(c.id)!, 0);
  let target = random() * total;
  for (const c of sorted) {
    target -= weights.get(c.id)!;
    if (target < 0) return c.id;
  }
  return sorted[sorted.length - 1]!.id;
}
