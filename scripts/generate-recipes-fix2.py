"""Deuxième correction de recettes publiées : génère la migration 0157.

Mexique, Tex-Mex et Amérique latine remis dans leur version d'origine, et seize ingrédients
ajoutés au référentiel. Nutrition : Anses, table Ciqual 2025 quand l'aliment y figure, sinon
médiane Open Food Facts (relevée le 28 décembre 2026, avec sa note de provenance) ; sans
assez de produits fiables, l'ingrédient n'est pas compté dans les valeurs nutritionnelles.

Usage : python3 scripts/generate-recipes-fix2.py > supabase/migrations/20261228000157_recettes_origine_amerique_latine.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_fix import run_fix  # noqa: E402

OFF = "référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026"
NOT_EATEN_BY = ["vegetarian", "vegan", "pescetarian"]

NEW = {
    "chipotle-adobo": {"name": "Piments chipotle en adobo", "category": "epicerie_salee", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["chipotle en adobo", "chipotles en adobo", "piment chipotle", "piments chipotle", "chipotle", "chiles chipotles adobados"],
                       "allergens": [], "diets": [],
                       "off": (66.67, 2.94, 10.0, 5.88, 1.0, 0.0, 3.33, 2.0,
                               f"Médiane de 69 boîtes de piments chipotle en sauce adobo {OFF} ; sucres et sel sur 68, fibres sur 61, acides gras saturés sur 59.")},
    "piment-guajillo": {"name": "Piment guajillo séché", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                        "aliases": ["piment guajillo", "piments guajillo", "chile guajillo", "chiles guajillo", "guajillo"],
                        "allergens": [], "diets": [], "no_nutrition": True},
    "piment-ancho": {"name": "Piment ancho séché", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["piment ancho", "piments ancho", "chile ancho", "chiles anchos", "ancho"],
                     "allergens": [], "diets": [], "no_nutrition": True},
    "piloncillo": {"name": "Piloncillo (sucre de canne brut)", "category": "epicerie_sucree", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["piloncillo", "panela", "sucre piloncillo", "sucre de canne brut"],
                   "allergens": [], "diets": [],
                   "off": (375.0, 0.0, 98.77, 98.77, 0.0, 0.0, 0.0, 0.0,
                           f"Médiane de 18 piloncillos {OFF} ; protéines sur 17, fibres et acides gras saturés sur 14.")},
    "piment-poblano": {"name": "Piment poblano", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                       "aliases": ["piment poblano", "piments poblanos", "poblano", "poblanos", "chile poblano", "chiles poblanos"],
                       "allergens": [], "diets": [], "no_nutrition": True},
    "tomatille": {"name": "Tomatilles", "category": "legumes", "dim": "mass", "density": None, "piece": None,
                  "aliases": ["tomatille", "tomatilles", "tomatillo", "tomatillos", "tomate verte du mexique"],
                  "allergens": [], "diets": [], "no_nutrition": True},
    "pate-achiote": {"name": "Pâte d'achiote (recado rojo)", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["pate d achiote", "achiote", "recado rojo", "pasta de achiote", "pate de rocou"],
                     "allergens": [], "diets": [], "no_nutrition": True},
    "queso-oaxaca": {"name": "Fromage d'Oaxaca (quesillo)", "category": "fromages", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["queso oaxaca", "fromage d oaxaca", "quesillo", "queso quesillo"],
                     "allergens": ["milk"], "diets": ["vegan"],
                     "off": (286.0, 21.5, 3.53, 1.6, 21.13, 14.08, 0.0, 1.7,
                             f"Médiane de 67 fromages d'Oaxaca {OFF} ; acides gras saturés sur 62, sel sur 59, sucres sur 54, fibres sur 47.")},
    "queso-fresco": {"name": "Queso fresco", "category": "fromages", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["queso fresco", "fromage queso fresco"],
                     "allergens": ["milk"], "diets": ["vegan"],
                     "off": (184.0, 11.0, 3.6, 3.6, 14.0, 8.2, None, 0.88,
                             f"Médiane de 9 queso fresco {OFF} ; sucres et acides gras saturés sur 8, fibres non renseignées.")},
    "mais-pozole": {"name": "Maïs pozolero (hominy)", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["mais pozolero", "maiz pozolero", "hominy", "mais pour pozole", "mais nixtamalise"],
                    "allergens": [], "diets": [],
                    "off": (61.54, 1.54, 12.5, 0.63, 0.77, 0.0, 1.54, 0.8,
                            f"Médiane de 51 conserves de maïs hominy {OFF} ; sucres et sel sur 50, acides gras saturés sur 48.")},
    "masa-harina": {"name": "Masa harina (farine de maïs nixtamalisé)", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                    "aliases": ["masa harina", "maseca", "harina de maiz nixtamalizado", "farine de mais nixtamalise", "masa"],
                    "allergens": [], "diets": [],
                    "off": (366.67, 7.14, 73.33, 1.0, 4.0, 0.0, 7.14, 0.0,
                            f"Médiane de 17 masa harina {OFF} ; fibres sur 13, acides gras saturés et sel sur 12.")},
    "tortilla-mais": {"name": "Tortillas de maïs", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                      "aliases": ["tortilla de mais", "tortillas de mais", "tortillas mais", "tostadas", "tortillas de maiz"],
                      "allergens": [], "diets": [],
                      "ciqual": (7813, "Tortilla souple (à garnir), à base de maïs", 316.0, 6.08, 58.0, 2.37, 5.57, 1.13, 3.57, 1.4)},
    "salsa-lizano": {"name": "Salsa Lizano", "category": "condiments", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["salsa lizano", "sauce lizano", "lizano"],
                     "allergens": [], "diets": [], "no_nutrition": True},
    "boeuf-carne-seca": {"name": "Carne seca (bœuf séché salé)", "category": "viandes", "dim": "mass", "density": None, "piece": None,
                   "aliases": ["carne seca", "carne de sol", "charque", "boeuf seche sale"],
                   "allergens": [], "diets": NOT_EATEN_BY, "no_nutrition": True},
    "clou-girofle": {"name": "Clou de girofle", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
                     "aliases": ["clou de girofle", "clous de girofle", "girofle"],
                     "allergens": [], "diets": [],
                     "ciqual": (11052, "Clou de girofle", 335.0, 5.97, 31.6, 2.38, 13.0, 3.95, 33.9, 0.69)},
    "origan": {"name": "Origan séché", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
               "aliases": ["origan", "origan seche", "origan mexicain"],
               "allergens": [], "diets": [],
               "ciqual": (11035, "Origan, séché", 265.0, 9.0, 26.4, 4.09, 4.28, 1.55, 42.5, 0.063)},
}

if __name__ == "__main__":
    run_fix(2, migration="0157", summary="Mexique, Tex-Mex et Amérique latine", new_ingredients=NEW)
