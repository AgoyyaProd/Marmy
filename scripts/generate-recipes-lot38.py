"""Trente-huitième lot de recettes originales (D7) : génère la migration 0134.

Europe centrale, de l'Est et du Nord (tag « monde ») : 12 plats, pour porter la région à 20
recettes. Nouvel ingrédient : saucisse fumée.

Usage : python3 scripts/generate-recipes-lot38.py > supabase/migrations/20261224000134_recipes_lot38_europe_nord.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "saucisse-fumee": {"name": "Saucisse fumée", "category": "viandes", "dim": "count", "density": None, "piece": 140,
                       "aliases": ["saucisse fumee", "saucisses fumees", "saucisse de montbeliard", "saucisse de morteau",
                                   "rookworst", "kielbasa", "saucisse polonaise"],
                       "allergens": [], "diets": ["vegetarian", "vegan", "pescetarian", "no_pork"],
                       "ciqual": (30102, "Saucisse fumée à cuire", 336.0, 15.6, None, 0.0, 30.4, None, 0.0, 2.04)},
}

if __name__ == "__main__":
    run(lot=38, migration="0134", ordinal="trente-huitième",
        summary="Europe centrale, de l'Est et du Nord",
        proteins="de 24 à 54 g de protéines par part", new_ingredients=NEW)
