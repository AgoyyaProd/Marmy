"""Quarante-quatrième lot de recettes originales (D7) : génère la migration 0141.

Maghreb (tag « monde ») : 25 plats, 2 petits-déjeuners et 6 desserts, pour porter la région à 50.
Nouveaux ingrédients (Ciqual) : dattes, sardines fraîches, fèves, frik.

Usage : python3 scripts/generate-recipes-lot44.py > supabase/migrations/20261225000141_recipes_lot44_maghreb.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "datte": {"name": "Datte", "category": "fruits", "dim": "mass", "density": None, "piece": None,
              "aliases": ["datte", "dattes", "datte seche", "dattes seches", "datte medjool", "datte deglet nour"],
              "allergens": [], "diets": [],
              "ciqual": (13011, "Datte, chair et peau, sans noyau, sèche", 287.0, 1.81, 64.7, 64.7, 0.25, 0.075, 7.3, 0.098)},
    "sardine": {"name": "Sardine", "category": "poissons", "dim": "mass", "density": None, "piece": None,
                "aliases": ["sardine", "sardines", "sardine fraiche", "sardines fraiches", "filet de sardine", "filets de sardines"],
                "allergens": ["fish"], "diets": ["vegetarian", "vegan"],
                "ciqual": (26065, "Sardine, crue", 160.0, 19.5, 0.0, 0.0, 9.17, 2.66, 0.0, 0.22)},
    "feve": {"name": "Fève", "category": "legumineuses", "dim": "mass", "density": None, "piece": None,
             "aliases": ["feve", "feves", "feves surgelees", "feves pelees", "feves fraiches"],
             "allergens": [], "diets": [],
             "ciqual": (20500, "Fève, bouillie/cuite à l'eau", 83.3, 8.06, 9.35, 0.4, 0.8, 0.16, 3.1, 0.025)},
    "frik": {"name": "Frik", "category": "feculents", "dim": "mass", "density": None, "piece": None,
             "aliases": ["frik", "freekeh", "ble vert concasse", "frik concasse"],
             "allergens": ["gluten"], "diets": [],
             "ciqual": (51510, "Frik (blé dur immature concassé), cru", 323.0, 9.62, 55.8, 0.0, 2.25, None, 19.3, 0.011)},
}

if __name__ == "__main__":
    run(lot=44, migration="0141", ordinal="quarante-quatrième",
        summary="Maghreb",
        proteins="de 20 à 70 g de protéines par part pour les plats", new_ingredients=NEW)
