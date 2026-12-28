"""Quatrième correction de recettes publiées : génère la migration 0159.

Europe, Turquie et Moyen-Orient remis dans leur version d'origine, et vingt ingrédients
ajoutés au référentiel. Nutrition : Anses, table Ciqual 2025 quand l'aliment y figure, sinon
médiane Open Food Facts (relevée le 28 décembre 2026) ; sans assez de produits fiables,
l'ingrédient n'est pas compté dans les valeurs nutritionnelles.

Usage : python3 scripts/generate-recipes-fix4.py > supabase/migrations/20261228000159_recettes_origine_europe_moyen_orient.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"
MEAT = ["vegetarian", "vegan", "pescetarian"]

NEW = {
    "piment-choricero": {"name": "Pulpe de piment choricero", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                         "aliases": ["piment choricero", "piments choriceros", "pulpe de choricero", "carne de pimiento choricero", "choricero"],
                         "allergens": [], "diets": [],
                         "off": (38.0, 1.5, 4.0, 2.2, 0.9, 0.3, 2.7, 0.1,
                                 f"Médiane de 29 pulpes de piment choricero {OFF} ; sel sur 24, fibres sur 7.")},
    "grelos": {"name": "Grelos (fanes de navet)", "category": "legumes", "dim": "mass", "density": None, "piece": None,
               "aliases": ["grelos", "fanes de navet", "feuilles de navet", "cime di rapa"],
               "allergens": [], "diets": [], "no_nutrition": True},
    "pain-epices": {"name": "Pain d'épices", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["pain d epices", "pain d epice", "lebkuchen"],
                    "allergens": ["gluten"], "diets": [],
                    "ciqual": (23200, "Pain d'épices, préemballé", 318.0, 3.14, 71.8, 40.8, 1.15, 0.24, 3.78, 0.62)},
    "fecule-pdt": {"name": "Fécule de pomme de terre", "category": "epicerie_salee", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["fecule de pomme de terre", "fecule de pommes de terre", "amidon de pomme de terre"],
                   "allergens": [], "diets": [],
                   "ciqual": (4090, "Fécule de pomme de terre", 348.0, 0.0, 86.3, None, 0.2, 0.039, 0.55, 0.0094)},
    "boudin-noir": {"name": "Boudin noir", "category": "viandes", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["boudin noir", "morcilla", "black pudding", "boudin"],
                    "allergens": [], "diets": MEAT + ["no_pork"],
                    "ciqual": (8703, "Boudin noir, à cuire", 297.0, 12.2, 0.29, 0.2, 27.1, 9.57, 1.42, 1.29)},
    "mousseron": {"name": "Mousserons séchés", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                  "aliases": ["mousseron", "mousserons", "mousserons seches", "faux mousserons", "moixernons"],
                  "allergens": [], "diets": [], "no_nutrition": True},
    "carpe": {"name": "Carpe", "category": "poissons", "dim": "mass", "density": None, "piece": None,
              "aliases": ["carpe", "filet de carpe", "carpe entiere"],
              "allergens": ["fish"], "diets": ["vegetarian", "vegan"],
              "ciqual": (27003, "Carpe,  élevage, crue", 114.0, 17.7, 0.0, 0.0, 4.76, 1.28, 0.0, 0.077)},
    "bonite": {"name": "Bonite", "category": "poissons", "dim": "mass", "density": None, "piece": None,
               "aliases": ["bonite", "bonito", "thon blanc frais", "germon frais"],
               "allergens": ["fish"], "diets": ["vegetarian", "vegan"],
               "ciqual": (26101, "Bonite ou bonite à dos rayé, crue", 161.0, 22.3, 0.0, 0.0, 8.01, 2.35, 0.0, 1.35)},
    "carvi": {"name": "Carvi", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
              "aliases": ["carvi", "graines de carvi", "cumin des pres", "kummel"],
              "allergens": [], "diets": [],
              "ciqual": (11064, "Carvi, graine", 334.0, 19.8, 11.9, 0.64, 14.6, 0.62, 38.0, 0.043)},
    "choucroute": {"name": "Choucroute crue", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["choucroute", "choucroute crue", "chou fermente", "sauerkraut"],
                   "allergens": [], "diets": [],
                   "off": (25.0, 1.3, 3.1, 1.4, 0.2, 0.0, 3.0, 1.4,
                           f"Médiane de 26 choucroutes crues {OFF} ; fibres sur 18.")},
    "safran": {"name": "Safran", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
               "aliases": ["safran", "pistils de safran", "safran en poudre"],
               "allergens": [], "diets": [],
               "ciqual": (11039, "Safran", 352.0, 11.4, 61.5, 42.4, 5.85, 1.59, 3.9, 0.37)},
    "requeson": {"name": "Requesón", "category": "fromages", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["requeson", "fromage requeson"],
                 "allergens": ["milk"], "diets": ["vegan"],
                 "off": (151.55, 10.0, 3.06, 2.79, 11.0, 7.6, None, 0.12,
                         f"Médiane de 70 requesones {OFF} ; sucres sur 69, sel sur 62, fibres non renseignées.")},
    "confiture-airelle": {"name": "Confiture d'airelles", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                          "aliases": ["confiture d airelles", "confiture airelles", "airelles", "lingonsylt", "confiture d airelle"],
                          "allergens": [], "diets": [],
                          "off": (199.8, 0.5, 50.0, 49.3, 0.3, 0.0, 1.49, 0.01,
                                  f"Médiane de 23 confitures d'airelles {OFF} ; sel sur 21, fibres sur 8.")},
    "pain-seigle": {"name": "Pain de seigle", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["pain de seigle", "pain complet au seigle", "rugbrod", "pumpernickel"],
                    "allergens": ["gluten"], "diets": [],
                    "ciqual": (7106, "Pain complet au seigle, préemballé", 213.0, 5.7, 39.5, 4.17, 0.9, 0.24, 8.2, 1.24)},
    "pate-filo": {"name": "Pâte filo", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                  "aliases": ["pate filo", "feuilles de filo", "pate phyllo", "filo"],
                  "allergens": ["gluten"], "diets": [],
                  "ciqual": (23445, "Pâte phyllo ou pâte filo, crue", 289.0, 7.1, 50.7, 0.18, 6.0, 1.47, 1.9, 1.21)},
    "tvorog": {"name": "Tvorog", "category": "oeufs_laitiers", "dim": "mass", "density": None, "piece": None,
               "aliases": ["tvorog", "twarog", "tvaroh", "fromage blanc russe"],
               "allergens": ["milk"], "diets": ["vegan"],
               "off": (118.3, 17.0, 3.0, 3.1, 5.0, 3.0, None, 0.1,
                       f"Médiane de 41 tvorogs {OFF} ; glucides sur 40, acides gras saturés sur 19, sucres sur 17, sel sur 10, fibres non renseignées.")},
    "kasar": {"name": "Kaşar", "category": "fromages", "dim": "mass", "density": None, "piece": None,
              "aliases": ["kasar", "kaşar", "kasar peyniri", "kashkaval"],
              "allergens": ["milk"], "diets": ["vegan"],
              "off": (337.0, 25.0, 0.6, 0.6, 25.8, 17.4, None, 1.9,
                      f"Médiane de 23 kaşar {OFF} ; sucres sur 22, fibres non renseignées.")},
    "citron-seche": {"name": "Citrons séchés (loomi)", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["citron seche", "citrons seches", "loomi", "limoo amani", "citron noir"],
                     "allergens": [], "diets": [], "no_nutrition": True},
    "fenugrec-feuille": {"name": "Feuilles de fenugrec séchées", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                         "aliases": ["feuilles de fenugrec", "fenugrec seche", "kasuri methi", "shanbalileh"],
                         "allergens": [], "diets": [], "no_nutrition": True},
    "sumac": {"name": "Sumac", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
              "aliases": ["sumac", "sumac moulu"],
              "allergens": [], "diets": [], "no_nutrition": True},
}

if __name__ == "__main__":
    run_fix(4, migration="0159", summary="Europe, Turquie et Moyen-Orient", new_ingredients=NEW)
