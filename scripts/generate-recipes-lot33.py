"""Trente-troisième lot de recettes originales (D7) : génère la migration 0129.

Boulangerie et bases (tag « boulangerie ») : pains, pâtes, sauces et bouillon faits maison.
Aucun nouvel ingrédient. Les recettes de pain ont un temps d'attente (pousse) compté dans la
durée totale.

Usage : python3 scripts/generate-recipes-lot33.py > supabase/migrations/20261224000129_recipes_lot33_boulangerie_bases.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

if __name__ == "__main__":
    run(lot=33, migration="0129", ordinal="trente-troisième",
        summary="boulangerie et bases faites maison",
        proteins="de 0 à 8 g de protéines par part (bases)")
