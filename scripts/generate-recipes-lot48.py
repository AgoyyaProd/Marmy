"""Quarante-sixième lot de recettes originales (D7) : génère la migration 0143.

Espagne (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
région à 50. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot48.py > supabase/migrations/20261225000145_recipes_lot48_europe_nord.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=48, migration="0145", ordinal="quarante-huitième",
        summary="Europe centrale et du Nord",
        proteins="de 22 à 51 g de protéines par part pour les plats", new_ingredients=NEW)
