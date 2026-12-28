"""Cinquante-huitième lot de recettes originales (D7) : génère la migration 0156.

Italie (tag « monde ») : panna cotta, affogato et bonet, possibles depuis la correction 0155. Aucun nouvel
ingrédient.

Usage : python3 scripts/generate-recipes-lot58.py > supabase/migrations/20261228000156_recipes_lot58_italie_desserts_2.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=58, migration="0156", ordinal="cinquante-huitième",
        summary="Italie, trois desserts de plus",
        proteins="sans objectif de protéines", new_ingredients=NEW)
