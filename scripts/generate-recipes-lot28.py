"""Vingt-huitième lot de recettes originales (D7) : génère la migration 0120.

Seize petits-déjeuners salés (tags « petit-dejeuner » et « sale », voir 0119) : le choix
« Salé » des réglages n'avait que huit recettes. Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot28.py > supabase/migrations/20261222000120_recipes_lot28_petits_dej_sales.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

if __name__ == "__main__":
    run(lot=28, migration="0120", ordinal="vingt-huitième",
        summary="petits-déjeuners salés",
        proteins="de 12 à 36 g de protéines par part")
