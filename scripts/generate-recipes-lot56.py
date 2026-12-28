"""Quarante-sixième lot de recettes originales (D7) : génère la migration 0143.

Espagne (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
région à 50. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot56.py > supabase/migrations/20261228000153_recipes_lot56_amerique_nord_royaume_uni_2.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=56, migration="0153", ordinal="cinquante-sixième",
        summary="Amérique du Nord et Royaume-Uni, deuxième lot",
        proteins="de 27 à 53 g de protéines par part pour les plats", new_ingredients=NEW)
