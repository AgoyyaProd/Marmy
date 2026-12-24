"""Trente-quatrième lot de recettes originales (D7) : génère la migration 0130.

Suite de la boulangerie et des bases (tag « boulangerie ») : pains, pâte à choux, bases sucrées et sauces.
Aucun nouvel ingrédient. Les recettes de pain ont un temps d'attente (pousse) compté dans la
durée totale.

Usage : python3 scripts/generate-recipes-lot34.py > supabase/migrations/20261224000130_recipes_lot34_boulangerie_bases.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

if __name__ == "__main__":
    run(lot=34, migration="0130", ordinal="trente-quatrième",
        summary="suite de la boulangerie et des bases faites maison",
        proteins="de 0 à 12 g de protéines par part (bases)")
