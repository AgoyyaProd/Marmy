"""Trente et unième lot de recettes originales (D7) : génère la migration 0124.

Neuf recettes (petits-déjeuners, boissons du matin, desserts) inspirées d'idées proposées par
le foyer, écrites ici sans reprendre leurs quantités, étapes ni textes. Un ingrédient ajouté :
- noix de coco râpée : valeurs Ciqual de la « noix de coco, chair, sèche » (la noix de coco
  râpée vendue en sachet est de la chair séchée) ; pas d'allergène réglementaire.
Prix : aucune source vérifiée, saisie manuelle uniquement.

Usage : python3 scripts/generate-recipes-lot31.py > supabase/migrations/20261223000124_recipes_lot31_petits_dej_desserts.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

# Valeurs Ciqual : code, nom, kcal, protéines, glucides, sucres, lipides, AG saturés, fibres,
# sel (pour 100 g).
NEW = {
    "noix-coco-rapee": {"name": "Noix de coco râpée", "category": "epicerie_sucree", "dim": "mass",
                        "density": None, "piece": None,
                        "aliases": ["noix de coco rapee", "coco rapee", "noix de coco"],
                        "allergens": [], "diets": [],
                        "ciqual": (15007, "Noix de coco, chair, sèche", 692.0, 6.83, 7.81, 6.93, 66.8, 60.6, 13.7, 0.076)},
}

if __name__ == "__main__":
    run(lot=31, migration="0124", ordinal="trente et unième",
        summary="petits-déjeuners, boissons du matin et desserts légers",
        proteins="de 3 à 33 g de protéines par part",
        new_ingredients=NEW)
