"""Septième correction de recettes publiées : génère la migration 0163.

Douze recettes du monde remises dans leur version d'origine, et sept ingrédients ajoutés au
référentiel. Nutrition : Anses, table Ciqual 2025 quand l'aliment y figure, sinon médiane
Open Food Facts (relevée le 28 décembre 2026) ; sans assez de produits fiables, l'ingrédient
n'est pas compté. Densité du rhum : USDA FoodData Central 14037 (rhum 40 %, 27,8 g la once
liquide). Prix : catégorie Open Prices vérifiée pour le rhum seulement.

Usage : python3 scripts/generate-recipes-fix7.py > supabase/migrations/20261228000163_recettes_origine_monde_suite.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"

NEW = {
    "rhum": {"name": "Rhum", "category": "boissons", "dim": "volume", "density": 0.94, "piece": None,
             "aliases": ["rhum", "rhum ambre", "rhum brun", "rhum blanc", "rhum agricole", "rum"],
             "allergens": [], "diets": [], "price": ("product", ["en:rums"], False),
             "ciqual": (1004, "Rhum", 234.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0025)},
    "kecap-manis": {"name": "Kecap manis (sauce soja sucrée)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["kecap manis", "ketjap manis", "sauce soja sucree", "sweet soy sauce"],
                    "allergens": ["soy", "gluten"], "diets": [],
                    "off": (228.0, 3.35, 52.05, 48.0, 0.1, 0.06, 0.0, 5.95,
                            f"Médiane de 52 kecap manis {OFF} ; sucres sur 50, fibres sur 24, sel sur 48.")},
    "riz-gluant": {"name": "Riz gluant", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["riz gluant", "riz glutineux", "sticky rice", "riz collant"],
                   "allergens": [], "diets": [],
                   "off": (355.0, 6.55, 80.0, 0.0, 0.75, 0.2, 0.8, 0.0,
                           f"Médiane de 40 riz gluants crus {OFF} ; fibres sur 24, sel sur 34.")},
    "citron-confit": {"name": "Citron confit au sel", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["citron confit", "citrons confits", "citron beldi", "citron confit au sel"],
                      "allergens": [], "diets": [],
                      "off": (30.0, 0.7, 3.25, 1.52, 0.4, 0.08, 3.3, 6.0,
                              f"Médiane de 42 citrons confits au sel {OFF} ; fibres sur 10.")},
    "pate-aji-amarillo": {"name": "Pâte d'ají amarillo", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                          "aliases": ["aji amarillo", "pate d aji amarillo", "piment jaune du perou", "aji amarillo paste"],
                          "allergens": [], "diets": [], "no_nutrition": True},
    "citronnelle": {"name": "Citronnelle fraîche", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["citronnelle", "tige de citronnelle", "lemongrass", "verveine des indes"],
                    "allergens": [], "diets": [], "no_nutrition": True},
    "eau-fleur-oranger": {"name": "Eau de fleur d'oranger", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                          "aliases": ["eau de fleur d oranger", "fleur d oranger", "eau de fleurs d oranger"],
                          "allergens": [], "diets": [], "no_nutrition": True},
}

if __name__ == "__main__":
    run_fix(7, migration="0163", summary="recettes du monde, suite", new_ingredients=NEW)
