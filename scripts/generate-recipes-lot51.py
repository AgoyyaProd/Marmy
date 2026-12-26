"""Quarante-sixième lot de recettes originales (D7) : génère la migration 0143.

Espagne (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
région à 50. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot51.py > supabase/migrations/20261226000148_recipes_lot51_mediterranee_orientale.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=51, migration="0148", ordinal="cinquante et unième",
        summary="Grèce, Turquie et Moyen-Orient",
        proteins="de 20 à 50 g de protéines par part pour les plats", new_ingredients=NEW)
