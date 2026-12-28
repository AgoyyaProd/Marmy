"""Neuvième correction de recettes publiées : génère la migration 0165.

Colombo de porc remis à la poudre à colombo, ingrédient ajouté en 0161.

Usage : python3 scripts/generate-recipes-fix9.py > supabase/migrations/20261228000165_recette_origine_colombo_porc.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

if __name__ == "__main__":
    run_fix(9, migration="0165", summary="colombo de porc", new_ingredients={})
