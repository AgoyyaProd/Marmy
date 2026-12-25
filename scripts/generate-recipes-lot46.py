"""Quarante-sixième lot de recettes originales (D7) : génère la migration 0143.

Afrique subsaharienne (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
région à 50. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot46.py > supabase/migrations/20261225000143_recipes_lot46_afrique.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=46, migration="0143", ordinal="quarante-sixième",
        summary="Afrique subsaharienne",
        proteins="de 20 à 58 g de protéines par part pour les plats", new_ingredients=NEW)
