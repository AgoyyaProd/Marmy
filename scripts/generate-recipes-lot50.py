"""Quarante-sixième lot de recettes originales (D7) : génère la migration 0143.

Espagne (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
région à 50. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot50.py > supabase/migrations/20261226000147_recipes_lot50_mexique.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=50, migration="0147", ordinal="cinquantième",
        summary="Mexique et Tex-Mex",
        proteins="de 26 à 49 g de protéines par part pour les plats", new_ingredients=NEW)
