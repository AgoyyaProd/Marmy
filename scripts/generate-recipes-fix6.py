"""Sixième correction de recettes publiées : génère la migration 0161.

Afrique, Antilles, Réunion, Madagascar et Maurice remis dans leur version d'origine, et
dix-huit ingrédients ajoutés au référentiel. Nutrition : Anses, table Ciqual 2025 quand
l'aliment y figure avec son énergie, sinon médiane Open Food Facts (relevée le 28 décembre
2026) ; sans assez de produits fiables, l'ingrédient n'est pas compté. Les pois d'Angole de
Ciqual (20833) n'ont pas d'énergie renseignée : la médiane Open Food Facts des pois en
conserve est utilisée à la place. L'injera vendue en France mêle souvent le teff à du blé
ou de l'orge : le gluten est déclaré par prudence.

Usage : python3 scripts/generate-recipes-fix6.py > supabase/migrations/20261228000161_recettes_origine_afrique_antilles.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"
SEA = ["vegetarian", "vegan"]

NEW = {
    "crabe": {"name": "Crabe", "category": "poissons", "dim": "mass", "density": None, "piece": None,
              "aliases": ["crabe", "crabes", "chair de crabe", "crabe de terre", "tourteau"],
              "allergens": ["crustaceans"], "diets": SEA,
              "ciqual": (10039, "Crabe, cru", 104.0, 19.5, 0.027, 0.0, 2.86, 0.46, 0.0, 0.69)},
    "maquereau-fume": {"name": "Maquereau fumé", "category": "poissons", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["maquereau fume", "poisson fume", "filet de maquereau fume"],
                       "allergens": ["fish"], "diets": SEA,
                       "ciqual": (26087, "Maquereau, fumé", 289.0, 19.8, 0.92, 0.0, 22.9, 5.26, 0.0, 1.54)},
    "niebe": {"name": "Niébé (cornille)", "category": "legumineuses", "dim": "mass", "density": None, "piece": None,
              "aliases": ["niebe", "cornille", "haricot cornille", "black eyed peas", "dolique a oeil noir"],
              "allergens": [], "diets": [],
              "off": (86.0, 5.0, 15.0, 0.5, 0.42, 0.0, 3.35, 0.4,
                      f"Médiane de 21 conserves de niébés {OFF} ; acides gras saturés sur 19, fibres sur 20.")},
    "pois-angole": {"name": "Pois d'Angole", "category": "legumineuses", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["pois d angole", "pois angole", "pois cajan", "gandules", "pigeon peas"],
                    "allergens": [], "diets": [],
                    "off": (92.31, 4.62, 16.92, 0.0, 0.0, 0.0, 3.92, 0.6,
                            f"Médiane de 34 conserves de pois d'Angole {OFF} ; acides gras saturés sur 31, fibres sur 32.")},
    "attieke": {"name": "Attiéké (semoule de manioc)", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                "aliases": ["attieke", "attiéké", "semoule de manioc", "couscous de manioc"],
                "allergens": [], "diets": [],
                "off": (370.0, 0.95, 87.0, 0.5, 0.9, 0.23, 4.2, 0.01,
                        f"Médiane de 20 attiékés déshydratés {OFF} ; la plupart des valeurs sur 19, fibres sur 13.")},
    "mil": {"name": "Mil", "category": "feculents", "dim": "mass", "density": None, "piece": None,
            "aliases": ["mil", "millet", "semoule de mil", "araw", "thiakry"],
            "allergens": [], "diets": [],
            "ciqual": (9330, "Mil complet, cru", 360.0, 11.0, 64.3, None, 4.22, 0.72, 8.5, 0.013)},
    "lait-caille": {"name": "Lait caillé", "category": "oeufs_laitiers", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["lait caille", "lait fermente sucre", "sow", "lait caillé sucré"],
                    "allergens": ["milk"], "diets": ["vegan"],
                    "off": (67.64, 3.2, 11.82, 4.4, 2.6, 1.3, 0.0, 0.05,
                            f"Médiane de 21 laits caillés {OFF} ; sucres sur 17, acides gras saturés et sel sur 15, fibres sur 3.")},
    "huile-palme-rouge": {"name": "Huile de palme rouge", "category": "matieres_grasses", "dim": "mass", "density": None, "piece": None,
                          "aliases": ["huile de palme rouge", "huile rouge", "zomi", "dende"],
                          "allergens": [], "diets": [],
                          "off": (900.0, 0.0, 0.0, 0.0, 100.0, 48.2, 0.0, 0.09,
                                  f"Médiane de 5 huiles de palme rouge non raffinées {OFF} ; fibres sur 2, sel sur 4.")},
    "confiture-goyave": {"name": "Confiture de goyave", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                         "aliases": ["confiture de goyave", "gelee de goyave", "goyave confite"],
                         "allergens": [], "diets": [],
                         "off": (243.0, 0.42, 60.0, 55.0, 0.2, 0.04, 1.2, 0.05,
                                 f"Médiane de 41 confitures de goyave {OFF} ; fibres sur 18, sel sur 35.")},
    "graine-moutarde": {"name": "Graines de moutarde", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                        "aliases": ["graines de moutarde", "graine de moutarde", "moutarde en grains", "mustard seeds"],
                        "allergens": ["mustard"], "diets": [], "no_nutrition": True},
    "feuille-dachine": {"name": "Feuilles de dachine (taro)", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                        "aliases": ["feuilles de dachine", "feuille de taro", "feuilles de madere", "calalou"],
                        "allergens": [], "diets": [], "no_nutrition": True},
    "feuille-ndole": {"name": "Feuilles de ndolé", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["ndole", "ndolé", "feuilles de ndole", "vernonia"],
                      "allergens": [], "diets": [], "no_nutrition": True},
    "feuille-manioc": {"name": "Feuilles de manioc", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["feuilles de manioc", "pondu", "saka saka", "sombe", "ravitoto"],
                       "allergens": [], "diets": [], "no_nutrition": True},
    "bredes-mafane": {"name": "Brèdes mafane", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["bredes mafane", "brede mafane", "cresson de para", "spilanthes", "bredes"],
                      "allergens": [], "diets": [], "no_nutrition": True},
    "bois-inde": {"name": "Bois d'Inde (feuilles)", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                  "aliases": ["bois d inde", "feuilles de bois d inde", "piment de la jamaique feuilles"],
                  "allergens": [], "diets": [], "no_nutrition": True},
    "poudre-colombo": {"name": "Poudre à colombo", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["poudre a colombo", "colombo", "epices colombo", "massale"],
                       "allergens": [], "diets": [], "no_nutrition": True},
    "berbere": {"name": "Berbéré (mélange d'épices éthiopien)", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                "aliases": ["berbere", "berbéré", "epices berbere", "berbere spice"],
                "allergens": [], "diets": [], "no_nutrition": True},
    "injera": {"name": "Injera (crêpe de teff)", "category": "feculents", "dim": "mass", "density": None, "piece": None,
               "aliases": ["injera", "enjera", "crepe de teff", "galette de teff"],
               "allergens": ["gluten"], "diets": [], "no_nutrition": True},
}

if __name__ == "__main__":
    run_fix(6, migration="0161", summary="Afrique, Antilles, Réunion, Madagascar et Maurice", new_ingredients=NEW)
