"""Cinquième correction de recettes publiées : génère la migration 0160.

Amérique du Nord, Royaume-Uni, Irlande et Suède remis dans leur version d'origine, et dix
ingrédients ajoutés au référentiel. Nutrition : Anses, table Ciqual 2025 quand l'aliment y
figure, sinon médiane Open Food Facts (relevée le 28 décembre 2026) ; sans assez de produits
fiables, l'ingrédient n'est pas compté. Densité du babeurre : USDA FoodData Central, SR Legacy
01088 « Milk, buttermilk, fluid, cultured, lowfat » (1 tasse de 236,6 ml = 245 g), soit
1,036 g/ml.

Usage : python3 scripts/generate-recipes-fix5.py > supabase/migrations/20261228000160_recettes_origine_amerique_nord_royaume_uni.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"
PORK = ["vegetarian", "vegan", "pescetarian", "no_pork"]

NEW = {
    "porc-demi-sel": {"name": "Porc demi-sel", "category": "viandes", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["porc demi sel", "petit sale", "palette demi sel", "poitrine demi sel", "bacon joint"],
                      "allergens": [], "diets": PORK,
                      "ciqual": (28550, "Poitrine de porc demi-sel", 270.0, 16.8, 1.3, 0.6, 22.0, 8.3, 0.0, 2.0)},
    "orge-perle": {"name": "Orge perlé", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["orge perle", "orge perlee", "orge mondee", "orge"],
                   "allergens": ["gluten"], "diets": [],
                   "ciqual": (9321, "Orge perlée, crue", 346.0, 9.91, 68.6, 0.8, 1.16, 0.24, 9.1, 0.023)},
    "chilisas": {"name": "Sauce chili suédoise (chilisås)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["chilisas", "chilisås", "sauce chili suedoise"],
                 "allergens": [], "diets": [],
                 "off": (82.0, 1.6, 14.0, 11.0, 0.0, 0.0, None, 2.06,
                         f"Médiane de 5 chilisås {OFF} ; fibres non renseignées.")},
    "andouille-cajun": {"name": "Andouille cajun (saucisse fumée)", "category": "viandes", "dim": "mass", "density": None, "piece": None,
                        "aliases": ["andouille cajun", "andouille de louisiane", "andouille sausage", "saucisse andouille"],
                        "allergens": [], "diets": PORK,
                        "off": (241.0, 16.47, 2.0, 0.98, 18.18, 6.53, 0.0, 1.8,
                                f"Médiane de 42 saucisses andouille de porc {OFF} ; sucres sur 39, fibres sur 34.")},
    "haddock": {"name": "Haddock fumé", "category": "poissons", "dim": "mass", "density": None, "piece": None,
                "aliases": ["haddock", "haddock fume", "eglefin fume", "filet de haddock"],
                "allergens": ["fish"], "diets": ["vegetarian", "vegan"],
                "ciqual": (26090, "Haddock (fumé) ou églefin fumé", 97.0, 22.6, 0.0, 0.0, 0.73, 0.17, 0.0, 1.91)},
    "biscuit-graham": {"name": "Biscuits Graham", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["biscuits graham", "graham crackers", "biscuit graham", "graham"],
                       "allergens": ["gluten"], "diets": [],
                       "off": (419.35, 6.45, 77.42, 25.81, 10.0, 1.61, 3.23, 1.09,
                               f"Médiane de 37 paquets de graham crackers {OFF} ; glucides et fibres sur 36, acides gras saturés sur 35.")},
    "provolone": {"name": "Provolone", "category": "fromages", "dim": "mass", "density": None, "piece": None,
                  "aliases": ["provolone", "provola"],
                  "allergens": ["milk"], "diets": ["vegan"],
                  "ciqual": (12716, "Provolone", 340.0, 25.6, 0.0, 0.0, 26.6, 17.1, 0.0, 2.19)},
    "babeurre": {"name": "Babeurre (lait ribot)", "category": "oeufs_laitiers", "dim": "volume", "density": 1.036, "piece": None,
                 "aliases": ["babeurre", "lait ribot", "lait battu", "buttermilk", "lait fermente"],
                 "allergens": ["milk"], "diets": ["vegan"],
                 "ciqual": (19801, "Lait fermenté à boire ou lait ribot, nature, maigre", 36.2, 3.33, 3.87, 3.87, 0.54, 0.34, 0.05, 0.11)},
    "sauce-piquante": {"name": "Sauce piquante au piment de Cayenne", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["sauce piquante", "hot sauce", "sauce au piment de cayenne", "red hot"],
                       "allergens": [], "diets": [], "no_nutrition": True},
    "grits": {"name": "Grits (maïs concassé)", "category": "feculents", "dim": "mass", "density": None, "piece": None,
              "aliases": ["grits", "corn grits", "mais concasse", "hominy grits"],
              "allergens": [], "diets": [],
              "off": (351.35, 7.5, 78.4, 0.0, 1.27, 0.0, 3.6, 0.0,
                      f"Médiane de 35 paquets de grits {OFF} ; lipides sur 34, sucres, acides gras saturés et fibres sur 31, sel sur 30.")},
}

if __name__ == "__main__":
    run_fix(5, migration="0160", summary="Amérique du Nord, Royaume-Uni, Irlande et Suède", new_ingredients=NEW)
