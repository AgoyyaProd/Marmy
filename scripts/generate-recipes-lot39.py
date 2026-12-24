"""Trente-neuvième lot de recettes originales (D7) : génère la migration 0135.

Réunion et Antilles (tag « monde ») : 17 plats, pour porter la région à 20 recettes.
Nouveaux ingrédients : morue salée, christophine, encornet.

Usage : python3 scripts/generate-recipes-lot39.py > supabase/migrations/20261224000135_recipes_lot39_reunion_antilles.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    # Ciqual n'a que la morue salée dessalée et cuite : c'est l'état où on la mange.
    "morue": {"name": "Morue salée", "category": "poissons", "dim": "mass", "density": None, "piece": None,
              "aliases": ["morue", "morue salee", "morue sechee", "bacalao", "bacalhau", "cabillaud sale"],
              "allergens": ["fish"], "diets": ["vegetarian", "vegan"],
              "ciqual": (26024, "Morue, salée, bouillie/cuite à l'eau", 113.0, 26.0, 0.0, 0.0, 1.01, 0.13, 0.0, 5.8)},
    "christophine": {"name": "Christophine", "category": "legumes", "dim": "count", "density": None, "piece": 300,
                     "aliases": ["christophine", "christophines", "chouchou", "chouchous", "chayote", "chayotte"],
                     "allergens": [], "diets": [],
                     "ciqual": (13128, "Chayote ou christophine ou chouchou, crue", 19.1, 0.82, 2.8, 1.66, 0.13, 0.028, 1.7, 0.005)},
    "encornet": {"name": "Encornet", "category": "poissons", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["encornet", "encornets", "calmar", "calmars", "calamar", "calamars", "chipiron", "chipirons"],
                 "allergens": ["molluscs"], "diets": ["vegetarian", "vegan"],
                 "ciqual": (10001, "Calmar ou calamar ou encornet, cru", 77.0, 14.4, 2.17, 0.0, 1.19, 0.28, 0.0, 0.61)},
}

if __name__ == "__main__":
    run(lot=39, migration="0135", ordinal="trente-neuvième",
        summary="Réunion et Antilles",
        proteins="de 27 à 65 g de protéines par part", new_ingredients=NEW)
