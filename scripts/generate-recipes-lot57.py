"""Cinquante-septième lot de recettes originales (D7) : génère la migration 0154.

Italie (tag « monde ») : 12 desserts, la région n'en comptant aucun. Aucun nouvel
ingrédient.

Usage : python3 scripts/generate-recipes-lot57.py > supabase/migrations/20261228000154_recipes_lot57_italie_desserts.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=57, migration="0154", ordinal="cinquante-septième",
        summary="Italie, douze desserts",
        proteins="sans objectif de protéines", new_ingredients=NEW)
