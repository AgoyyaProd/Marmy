"""Quarante-cinquième lot de recettes originales (D7) : génère la migration 0142.

Japon (tag « monde ») : 25 plats, 2 petits-déjeuners et 4 desserts, pour porter la région à 50.
Nouvel ingrédient (Ciqual) : feuilles de nori.

Usage : python3 scripts/generate-recipes-lot45.py > supabase/migrations/20261225000142_recipes_lot45_japon.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "nori": {"name": "Feuille de nori", "category": "epicerie_salee", "dim": "count", "density": None, "piece": 3,
             "aliases": ["nori", "feuille de nori", "feuilles de nori", "algue nori", "algues nori", "nori grille"],
             "allergens": [], "diets": [],
             "ciqual": (20987, "Nori (Porphyra sp., Pyropia), séchée ou déshydratée", 257.0, 30.2, 11.7, 0.0, 1.77, 0.46, 36.8, 4.75)},
}

if __name__ == "__main__":
    run(lot=45, migration="0142", ordinal="quarante-cinquième",
        summary="Japon",
        proteins="de 27 à 61 g de protéines par part pour les plats", new_ingredients=NEW)
