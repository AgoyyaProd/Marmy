"""Quarantième lot de recettes originales (D7) : génère la migration 0136.

Espagne (tag « monde ») : 14 plats, pour porter l'Espagne à 20 recettes. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot40.py > supabase/migrations/20261224000136_recipes_lot40_espagne.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

if __name__ == "__main__":
    run(lot=40, migration="0136", ordinal="quarantième",
        summary="Espagne",
        proteins="de 20 à 63 g de protéines par part")
