/** Rayon des produits vendus surgelés (ingredients.is_frozen). */
export const FROZEN_AISLE = "surgeles";

/** Catégories d'ingrédients, dans l'ordre d'un parcours en magasin (rayons). */
export const AISLES: { category: string; label: string }[] = [
  { category: "fruits", label: "Fruits" },
  { category: "legumes", label: "Légumes" },
  { category: "viandes", label: "Boucherie" },
  { category: "poissons", label: "Poissonnerie" },
  { category: "oeufs_laitiers", label: "Crèmerie" },
  { category: "fromages", label: "Fromages" },
  { category: "feculents", label: "Pâtes, riz, pain" },
  { category: "legumineuses", label: "Légumineuses" },
  { category: "epicerie_salee", label: "Épicerie salée" },
  { category: "epicerie_sucree", label: "Épicerie sucrée" },
  { category: "condiments", label: "Sauces et condiments" },
  { category: "epices_herbes", label: "Épices et herbes" },
  { category: "matieres_grasses", label: "Huiles et beurre" },
  { category: "boissons", label: "Boissons" },
  // Rayon de magasin, pas une catégorie d'aliment : produits marqués « surgelé » (is_frozen).
  { category: FROZEN_AISLE, label: "Surgelés" },
];

const LABELS = new Map(AISLES.map((a) => [a.category, a.label]));

/** Rayons qui sont aussi des catégories d'aliment (tous sauf « Surgelés »). */
export const FOOD_CATEGORIES = AISLES.filter((a) => a.category !== FROZEN_AISLE);

export function isAisleCategory(category: string): boolean {
  return FOOD_CATEGORIES.some((a) => a.category === category);
}

export function categoryLabel(category: string): string {
  return LABELS.get(category) ?? "Autres";
}
