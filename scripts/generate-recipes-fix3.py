"""Troisième correction de recettes publiées : génère la migration 0158.

Chine, Japon, Corée, Inde et houmous remis dans leur version d'origine, et quatorze
ingrédients ajoutés au référentiel. Nutrition : Anses, table Ciqual 2025 quand l'aliment y
figure, sinon médiane Open Food Facts (relevée le 28 décembre 2026) ; sans assez de produits
fiables, l'ingrédient n'est pas compté dans les valeurs nutritionnelles. Densité du saké :
USDA FoodData Central, SR Legacy 43479 « Alcoholic beverage, rice (sake) » (1 fl oz de
29,57 ml = 29,1 g), soit 0,984 g/ml ; le mirin et le vin de Shaoxing, sans densité vérifiée,
sont en masse.

Usage : python3 scripts/generate-recipes-fix3.py > supabase/migrations/20261228000158_recettes_origine_asie_inde.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"

NEW = {
    "anis-etoile": {"name": "Anis étoilé (badiane)", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["anis etoile", "badiane", "etoile de badiane", "etoiles de badiane"],
                    "allergens": [], "diets": [], "no_nutrition": True},
    "poivre-sichuan": {"name": "Poivre du Sichuan", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["poivre du sichuan", "poivre de sichuan", "baies de sichuan", "huajiao"],
                       "allergens": [], "diets": [], "no_nutrition": True},
    "vin-shaoxing": {"name": "Vin de Shaoxing (vin de riz chinois)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["vin de shaoxing", "shaoxing", "vin de riz chinois", "vin jaune chinois", "huadiao"],
                     "allergens": ["gluten", "sulphites"], "diets": [],
                     "off": (108.0, 0.5, 1.8, 0.9, 0.25, 0.05, 0.25, 1.24,
                             f"Médiane de 10 vins de Shaoxing de cuisine {OFF} ; protéines, sucres, lipides et acides gras saturés sur 8, sel sur 7, fibres sur 6.")},
    "doubanjiang": {"name": "Pâte de fèves pimentée (doubanjiang)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["doubanjiang", "toban djan", "pate de feves pimentee", "pate de feves au piment"],
                    "allergens": ["gluten", "soy"], "diets": [], "no_nutrition": True},
    "doenjang": {"name": "Doenjang (pâte de soja coréenne)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["doenjang", "pate de soja coreenne", "pate de soja fermentee"],
                 "allergens": ["soy"], "diets": [], "no_nutrition": True},
    "mirin": {"name": "Mirin", "category": "condiments", "dim": "mass", "density": None, "piece": None,
              "aliases": ["mirin", "hon mirin", "aji mirin", "vin de riz doux"],
              "allergens": [], "diets": [],
              "off": (255.55, 0.0, 59.0, 42.0, 0.0, 0.0, 0.0, 0.06,
                      f"Médiane de 58 mirins {OFF} ; lipides sur 57, sucres sur 54, sel sur 51, acides gras saturés sur 44, fibres sur 18.")},
    "sake": {"name": "Saké", "category": "condiments", "dim": "volume", "density": 0.984, "piece": None,
             "aliases": ["sake", "saké", "sake de cuisine", "alcool de riz"],
             "allergens": [], "diets": [],
             "ciqual": (1026, "Saké ou alcool de riz", 113.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.005)},
    "dashi": {"name": "Dashi en poudre", "category": "condiments", "dim": "mass", "density": None, "piece": None,
              "aliases": ["dashi", "dashi en poudre", "hondashi", "bouillon dashi"],
              "allergens": ["fish"], "diets": ["vegetarian", "vegan"], "no_nutrition": True},
    "panko": {"name": "Panko (chapelure japonaise)", "category": "epicerie_salee", "dim": "mass", "density": None, "piece": None,
              "aliases": ["panko", "chapelure panko", "chapelure japonaise"],
              "allergens": ["gluten"], "diets": [],
              "off": (366.67, 11.0, 75.0, 3.33, 1.5, 0.2, 3.57, 0.52,
                      f"Médiane de 31 chapelures panko {OFF} ; glucides, lipides et sel sur 30, acides gras saturés sur 27, fibres sur 17.")},
    "haricot-azuki": {"name": "Haricots azukis", "category": "legumineuses", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["azuki", "azukis", "haricot azuki", "haricots azukis", "haricots azuki", "adzuki"],
                      "allergens": [], "diets": [],
                      "off": (311.0, 20.0, 50.2, 2.1, 0.5, 0.2, 12.7, 0.01,
                              f"Médiane de 13 paquets d'azukis secs {OFF} ; sel et fibres sur 10.")},
    "lentille-urad": {"name": "Lentilles noires urad", "category": "legumineuses", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["urad", "urad dal", "lentilles urad", "lentilles noires", "haricot mungo noir", "black gram"],
                      "allergens": [], "diets": [],
                      "off": (340.71, 23.13, 60.0, 2.13, 1.43, 0.0, 20.0, 0.07,
                              f"Médiane de 16 paquets d'urad dal {OFF} ; fibres sur 15, sel sur 14, sucres sur 11, acides gras saturés sur 10.")},
    "noix-cajou": {"name": "Noix de cajou", "category": "epicerie_salee", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["noix de cajou", "cajou", "noix de cajou nature", "anacarde"],
                   "allergens": ["tree_nuts"], "diets": [],
                   "ciqual": (15054, "Noix de cajou, grillée, sans sel ajouté", 618.0, 17.4, 21.3, 6.64, 48.1, 8.24, 8.4, 0.015)},
    "cardamome": {"name": "Cardamome en poudre", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                  "aliases": ["cardamome", "cardamome en poudre", "cardamome moulue"],
                  "allergens": [], "diets": [],
                  "ciqual": (11075, "Cardamome, poudre", 321.0, 10.8, 40.5, None, 6.7, None, 28.0, 0.045)},
    "tahin": {"name": "Tahin (purée de sésame)", "category": "epicerie_salee", "dim": "mass", "density": None, "piece": None,
              "aliases": ["tahin", "tahini", "tahine", "puree de sesame", "creme de sesame", "pate de sesame"],
              "allergens": ["sesame"], "diets": [],
              "ciqual": (15203, "Tahin ou purée de sésame", 631.0, 17.7, 13.8, 0.49, 53.4, 7.48, 7.0, 0.19)},
}

if __name__ == "__main__":
    run_fix(3, migration="0158", summary="Chine, Japon, Corée, Inde et houmous", new_ingredients=NEW)
