"""Vingt-neuvième lot de recettes originales (D7) : génère la migration 0122.

Douze petits-déjeuners salés simples (15 minutes au plus en cuisine), inspirés d'autres
pays, pour les matins de semaine. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot29.py > supabase/migrations/20261222000122_recipes_lot29_petits_dej_simples.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

if __name__ == "__main__":
    run(lot=29, migration="0122", ordinal="vingt-neuvième",
        summary="petits-déjeuners salés simples",
        proteins="de 9 à 25 g de protéines par part")
