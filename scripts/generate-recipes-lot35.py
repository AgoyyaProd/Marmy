"""Trente-cinquième lot de recettes originales (D7) : génère la migration 0131.

Recettes du monde (tag « monde ») pour les cuisines peu présentes : Corée, Japon, Asie du Sud-Est,
Amérique latine, Afrique, Réunion, Europe centrale et du Nord, Espagne. Aucun nouvel ingrédient.
Aucun nouvel ingrédient. Les recettes de pain ont un temps d'attente (pousse) compté dans la
durée totale.

Usage : python3 scripts/generate-recipes-lot35.py > supabase/migrations/20261224000131_recipes_lot35_monde.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

if __name__ == "__main__":
    run(lot=35, migration="0131", ordinal="trente-cinquième",
        summary="recettes du monde (Corée, Japon, Asie du Sud-Est, Amérique latine, Afrique, Réunion, Europe du Nord, Espagne)",
        proteins="de 21 à 61 g de protéines par part")
