"""Quarante et unième lot de recettes originales (D7) : génère la migration 0138.

Corée, suite (tag « monde ») : kimchi maison et 7 plats au kimchi ou au gochujang (ingrédients
ajoutés en 0137, valeurs Open Food Facts). Nouvel ingrédient : chou chinois.

Usage : python3 scripts/generate-recipes-lot41.py > supabase/migrations/20261224000138_recipes_lot41_coree_kimchi.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "chou-chinois": {"name": "Chou chinois", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["chou chinois", "choux chinois", "pe-tsai", "pe tsai", "pe-tsaie", "chou de napa", "chou napa"],
                     "allergens": [], "diets": [],
                     "ciqual": (20167, "Chou chinois pé-tsaï, cru", 16.4, 1.25, 2.1, 0.82, 0.2, 0.042, 0.73, 0.023)},
}

if __name__ == "__main__":
    run(lot=41, migration="0138", ordinal="quarante et unième",
        summary="Corée : kimchi maison et plats au kimchi ou au gochujang",
        proteins="de 23 à 61 g de protéines par part pour les plats", new_ingredients=NEW)
