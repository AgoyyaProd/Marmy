"""Première correction de recettes publiées : génère la migration 0155.

Desserts italiens du lot 57 remis dans leur version d'origine, et huit ingrédients ajoutés au
référentiel (dont la glace à la vanille, pour l'affogato du lot 58).
Nutrition : Anses, table Ciqual 2025, sauf les amaretti (absents de Ciqual : médiane Open Food
Facts). Densités du café et du marsala : USDA FoodData Central, SR Legacy 14210 « Beverages,
coffee, brewed, espresso, restaurant-prepared » (1 fl oz de 29,57 ml = 29,6 g) et 14057
« Alcoholic beverage, wine, dessert, sweet » (1 fl oz = 29,5 g), soit 1,00 g/ml.

Usage : python3 scripts/generate-recipes-fix1.py > supabase/migrations/20261228000155_recettes_origine_desserts_italiens.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

NEW = {
    "cafe": {"name": "Café expresso", "category": "boissons", "dim": "volume", "density": 1.0, "piece": None,
             "aliases": ["cafe", "cafe expresso", "expresso", "espresso", "cafe serre", "cafe noir", "cafe fort"],
             "allergens": [], "diets": [],
             "ciqual": (18071, "Café expresso, non instantané, sans sucres ajoutés, prêt à boire", 6.54, 0.25, 1.16, 0.0, 0.2, 0.092, 0.0, 0.0071)},
    "marsala": {"name": "Marsala", "category": "condiments", "dim": "volume", "density": 1.0, "piece": None,
                "aliases": ["marsala", "vin de marsala", "marsala sec", "marsala doux"],
                "allergens": ["sulphites"], "diets": [],
                "ciqual": (1015, "Marsala", 211.0, 0.1, 27.9, 27.9, 0.0, 0.0, 0.0, 0.01)},
    "pignon": {"name": "Pignons de pin", "category": "epicerie_salee", "dim": "mass", "density": None, "piece": None,
               "aliases": ["pignon", "pignons", "pignons de pin", "pignon de pin", "pinoli"],
               "allergens": ["tree_nuts"], "diets": [],
               "ciqual": (15025, "Pignon de pin", 712.0, 13.7, 2.93, 1.83, 68.4, 4.9, 10.0, 0.023)},
    "romarin": {"name": "Romarin frais", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                "aliases": ["romarin", "romarin frais", "brin de romarin", "brins de romarin"],
                "allergens": [], "diets": [],
                "ciqual": (11068, "Romarin, frais", 121.0, 3.31, 6.6, None, 5.86, 2.84, 14.1, 0.065)},
    "biscuit-cuillere": {"name": "Biscuits à la cuillère", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                         "aliases": ["biscuit a la cuillere", "biscuits a la cuillere", "biscuits cuillere", "boudoirs", "boudoir", "savoiardi"],
                         "allergens": ["gluten", "eggs"], "diets": ["vegan"],
                         "ciqual": (24430, "Biscuit sec aux oeufs à la cuillère (cuiller) ou boudoir", 366.0, 7.75, 74.5, 48.8, 3.4, 1.17, 2.9, 0.3)},
    "gelatine": {"name": "Gélatine en feuilles", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["gelatine", "gelatine en feuilles", "feuilles de gelatine", "feuille de gelatine", "gelatine alimentaire"],
                 "allergens": [], "diets": ["vegetarian", "vegan", "pescetarian", "no_pork"],
                 "ciqual": (11007, "Gélatine, sèche", 348.0, 86.9, 0.0, 0.0, 0.1, 0.036, 0.0, 0.75)},
    "amaretti": {"name": "Amaretti", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["amaretti", "amarettis", "biscuits amaretti"],
                 "allergens": ["tree_nuts", "eggs"], "diets": ["vegan"],
                 "off": (436.0, 8.6, 68.0, 57.0, 10.8, 1.2, 3.0, 0.12,
                         "Médiane de 39 amaretti référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 22 produits.")},
    "glace-vanille": {"name": "Glace à la vanille", "category": "oeufs_laitiers", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["glace vanille", "glace a la vanille", "creme glacee vanille", "creme glacee a la vanille", "gelato vanille"],
                      "allergens": ["milk"], "diets": ["vegan"], "frozen": True,
                      "ciqual": (39515, "Glace ou crème glacée, en bac", 191.0, 2.55, 26.1, 21.9, 8.4, 5.44, 0.0, 0.12)},
}

if __name__ == "__main__":
    run_fix(1, migration="0155", summary="desserts italiens du lot 57", new_ingredients=NEW)
