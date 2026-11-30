import { normalizeText } from "@/domain/recipes/compatibility";

/** Clé de regroupement des produits créés par les foyers : casse, accents, pluriel simple. */
export function requestKey(name: string): string {
  return normalizeText(name)
    .split(" ")
    .map((w) => (w.length > 3 ? w.replace(/[sx]$/, "") : w))
    .join(" ");
}
