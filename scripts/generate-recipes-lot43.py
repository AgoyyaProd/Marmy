"""Quarante-troisième lot de recettes originales (D7) : génère la migration 0140.

Asie du Sud-Est (tag « monde ») : 31 plats et 4 desserts, pour porter la région à 50.
Aucun nouvel ingrédient.

Usage : python3 scripts/generate-recipes-lot43.py > supabase/migrations/20261225000140_recipes_lot43_asie_sud_est.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {}

if __name__ == "__main__":
    run(lot=43, migration="0140", ordinal="quarante-troisième",
        summary="Asie du Sud-Est",
        proteins="de 29 à 66 g de protéines par part pour les plats", new_ingredients=NEW)
