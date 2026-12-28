"""Huitième correction de recettes publiées : génère la migration 0164.

Dix-neuf recettes remises dans leur version d'origine, et douze ingrédients ajoutés au
référentiel. Nutrition : Anses, table Ciqual 2025 quand l'aliment y figure, sinon médiane
Open Food Facts (relevée le 28 décembre 2026) ; sans assez de produits fiables, l'ingrédient
n'est pas compté. Prix : aucune catégorie Open Prices n'a assez de relevés en France.

Usage : python3 scripts/generate-recipes-fix8.py > supabase/migrations/20261228000164_recettes_origine_monde_fin.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"
SEA = ["vegetarian", "vegan"]
MEAT = ["vegetarian", "vegan", "pescetarian"]

NEW = {
    "chevreau": {"name": "Chevreau (viande)", "category": "viandes", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["chevreau", "viande de chevre", "cabri", "goat", "curry goat"],
                 "allergens": [], "diets": MEAT,
                 "ciqual": (21800, "Chevreau, viande crue", 103.0, 20.6, 0.0, 0.0, 2.31, 0.71, 0.0, 0.21)},
    "poulpe": {"name": "Poulpe", "category": "poissons", "dim": "mass", "density": None, "piece": None,
               "aliases": ["poulpe", "pieuvre", "chatrou", "octopus"],
               "allergens": ["molluscs"], "diets": SEA,
               "ciqual": (10018, "Poulpe, cru", 60.1, 12.9, 0.97, 0.0, 0.5, 0.16, 0.0, 0.68)},
    "palourde": {"name": "Palourdes", "category": "poissons", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["palourde", "palourdes", "clam", "clams", "praire", "vongole"],
                 "allergens": ["molluscs"], "diets": SEA,
                 "ciqual": (10017, "Clam, praire ou palourde, cru", 80.5, 11.5, 2.66, 0.0, 2.65, 0.21, 0.0, 0.82)},
    "vermicelle-patate-douce": {"name": "Vermicelles de patate douce", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                                "aliases": ["vermicelles de patate douce", "dangmyeon", "nouilles de patate douce", "vermicelle de patate douce"],
                                "allergens": [], "diets": [],
                                "off": (348.0, 0.0, 83.58, 0.0, 0.0, 0.0, 0.59, 0.0,
                                        f"Médiane de 17 vermicelles de patate douce {OFF} ; fibres sur 6, sel sur 13.")},
    "feuille-combava": {"name": "Feuilles de combava", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                        "aliases": ["feuilles de combava", "feuille de combava", "kaffir", "feuilles de lime kaffir"],
                        "allergens": [], "diets": [], "no_nutrition": True},
    "galanga": {"name": "Galanga", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                "aliases": ["galanga", "galangal", "gingembre thai"],
                "allergens": [], "diets": [], "no_nutrition": True},
    "smen": {"name": "Smen (beurre fermenté)", "category": "matieres_grasses", "dim": "mass", "density": None, "piece": None,
             "aliases": ["smen", "smen beldi", "beurre rance", "beurre fermente"],
             "allergens": ["milk"], "diets": ["vegan"], "no_nutrition": True},
    "poudre-massale": {"name": "Poudre de massalé", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["poudre de massale", "epices massale", "massale reunionnais"],
                       "allergens": [], "diets": [], "no_nutrition": True},
    "pate-crevette": {"name": "Pâte de crevettes (bagoong)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["pate de crevettes", "bagoong", "belacan", "terasi", "kapi"],
                      "allergens": ["crustaceans"], "diets": SEA, "no_nutrition": True},
    "guascas": {"name": "Guascas (herbe séchée)", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                "aliases": ["guascas", "guasca", "galinsoga"],
                "allergens": [], "diets": [], "no_nutrition": True},
    "ginseng": {"name": "Ginseng (racine)", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                "aliases": ["ginseng", "racine de ginseng", "insam"],
                "allergens": [], "diets": [], "no_nutrition": True},
    "jujube": {"name": "Jujubes séchées", "category": "fruits", "dim": "mass", "density": None, "piece": None,
               "aliases": ["jujube", "jujubes", "datte chinoise", "dattes chinoises", "daechu"],
               "allergens": [], "diets": [], "no_nutrition": True},
}

if __name__ == "__main__":
    run_fix(8, migration="0164", summary="recettes du monde, fin", new_ingredients=NEW)
