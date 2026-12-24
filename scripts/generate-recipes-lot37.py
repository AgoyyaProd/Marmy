"""Trente-septième lot de recettes originales (D7) : génère la migration 0133.

Afrique subsaharienne (tag « monde ») : 14 plats, pour porter l'Afrique à 20 recettes.
Nouveaux ingrédients : banane plantain, gombo.

Usage : python3 scripts/generate-recipes-lot37.py > supabase/migrations/20261224000133_recipes_lot37_afrique.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "banane-plantain": {"name": "Banane plantain", "category": "fruits", "dim": "count", "density": None, "piece": 250,
                        "aliases": ["banane plantain", "bananes plantain", "plantain", "plantains", "banane a cuire"],
                        "allergens": [], "diets": [],
                        "ciqual": (53100, "Banane plantain, crue", 132.0, 1.3, 29.6, None, 0.37, 0.14, 2.3, 0.01)},
    "gombo": {"name": "Gombo", "category": "legumes", "dim": "mass", "density": None, "piece": None,
              "aliases": ["gombo", "gombos", "okra", "okras"], "allergens": [], "diets": [],
              "ciqual": (58100, "Gombo, fruit, cru", 31.0, 1.93, 3.8, 1.48, 0.19, 0.026, 3.2, 0.018)},
}

if __name__ == "__main__":
    run(lot=37, migration="0133", ordinal="trente-septième",
        summary="Afrique subsaharienne",
        proteins="de 21 à 63 g de protéines par part", new_ingredients=NEW)
