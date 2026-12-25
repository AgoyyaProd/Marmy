"""Quarante-deuxième lot de recettes originales (D7) : génère la migration 0139.

Amérique latine hors Mexique (tag « monde ») : 38 plats et 6 desserts, pour porter la région à 50.
Nouveaux ingrédients : manioc, lait concentré sucré, confiture de lait (Ciqual) ; haricots noirs
et farine de manioc (médianes Open Food Facts, absents de Ciqual).

Usage : python3 scripts/generate-recipes-lot42.py > supabase/migrations/20261225000139_recipes_lot42_amerique_latine.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

NEW = {
    "manioc": {"name": "Manioc", "category": "legumes", "dim": "mass", "density": None, "piece": None,
               "aliases": ["manioc", "maniocs", "yuca", "cassave", "mandioca", "aipim"], "allergens": [], "diets": [],
               "ciqual": (54031, "Manioc, racine crue", 157.0, 1.36, 36.3, 1.7, 0.28, 0.074, 1.8, 0.035)},
    "lait-concentre-sucre": {"name": "Lait concentré sucré", "category": "oeufs_laitiers", "dim": "mass", "density": None, "piece": None,
                             "aliases": ["lait concentre sucre", "lait concentre", "lait condense", "leite condensado"],
                             "allergens": ["milk"], "diets": ["vegan"],
                             "ciqual": (19027, "Lait concentré sucré, entier", 327.0, 7.7, 56.5, 56.5, 7.87, 5.23, 0.0, 0.21)},
    "confiture-lait": {"name": "Confiture de lait", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["confiture de lait", "dulce de leche", "doce de leite", "cajeta"],
                       "allergens": ["milk"], "diets": ["vegan"],
                       "ciqual": (31040, "Confiture de lait", 340.0, 6.84, 61.7, 49.7, 7.35, 4.53, 0.0, 0.32)},
    "haricot-noir": {"name": "Haricot noir", "category": "legumineuses", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["haricot noir", "haricots noirs", "feijao preto", "frijoles negros", "caraotas", "black beans"],
                     "allergens": [], "diets": [],
                     "off": (93.5, 6.05, 11.75, 0.55, 0.6, 0.1, 6.9, 0.62,
                             "Médiane de 10 haricots noirs cuits ou en conserve vendus en France (Open Food Facts, ODbL), relevée le 25 décembre 2026 ; fibres sur 9 produits.")},
    "farine-manioc": {"name": "Farine de manioc", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["farine de manioc", "farinha de mandioca", "farine de cassave", "cassava flour"],
                      "allergens": [], "diets": [],
                      "off": (352.0, 1.6, 86.0, 0.0, 0.0, 0.0, 7.14, 0.01,
                              "Médiane de 11 farines de manioc référencées sur Open Food Facts (ODbL), relevée le 25 décembre 2026 ; fibres sur 7 produits, sel sur 8.")},
}

if __name__ == "__main__":
    run(lot=42, migration="0139", ordinal="quarante-deuxième",
        summary="Amérique latine hors Mexique",
        proteins="de 22 à 67 g de protéines par part pour les plats", new_ingredients=NEW)
