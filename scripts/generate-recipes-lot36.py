"""Trente-sixième lot de recettes originales (D7) : génère la migration 0132.

Corée (tag « monde ») : 17 plats, pour porter la Corée à 20 recettes. Sans kimchi ni gochujang,
absents de Ciqual. Nouvel ingrédient : vermicelle de soja.

Usage : python3 scripts/generate-recipes-lot36.py > supabase/migrations/20261224000132_recipes_lot36_coree.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "vermicelle-soja": {"name": "Vermicelle de soja", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                        "aliases": ["vermicelle de soja", "vermicelles de soja", "vermicelle chinois", "vermicelles de haricot mungo",
                                    "dangmyeon", "nouilles de patate douce", "glass noodles"],
                        "allergens": [], "diets": [],
                        "ciqual": (9902, "Vermicelles de soja sèches, crues", 343.0, 0.29, 84.7, 0.0, 0.14, 0.0, 1.6, 0.039)},
}

if __name__ == "__main__":
    run(lot=36, migration="0132", ordinal="trente-sixième",
        summary="Corée : plats sans kimchi ni gochujang",
        proteins="de 19 à 65 g de protéines par part (5 g pour le hotteok, un goûter)", new_ingredients=NEW)
