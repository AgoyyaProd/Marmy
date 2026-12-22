"""Trentième lot de recettes originales (D7) : génère la migration 0123.

Dix-neuf plats inspirés d'intitulés de plats traiteur proposés par le foyer (recettes écrites
ici, aucun texte repris). Trois ingrédients ajoutés :
- spaetzle : pâtes fraîches aux œufs alsaciennes, achetées ou faites maison. Ciqual n'a pas
  de spaetzle : valeurs des « pâtes fraîches aux œufs, crues », même composition (farine,
  œufs) ; allergènes gluten et œufs, incompatibles avec un régime végan ;
- aneth (frais), rangé avec les herbes ;
- bière (blonde, 4-5°), rangée avec le vin dans les condiments ; contient du gluten (orge).
Prix : aucune source vérifiée, saisie manuelle uniquement.

Retire aussi (archive) le pain perdu salé du lot 28 (0120), doublon du plat
« pain-perdu-sale-jambon-emmental » déjà au catalogue.

Usage : python3 scripts/generate-recipes-lot30.py > supabase/migrations/20261222000123_recipes_lot30_plats_traiteur.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

# Valeurs Ciqual : code, nom, kcal, protéines, glucides, sucres, lipides, AG saturés, fibres,
# sel (pour 100 g).
NEW = {
    "spaetzle": {"name": "Spaetzle", "category": "feculents", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["spaetzle", "spaetzles", "spätzle", "spatzle", "spaetzli", "knepfle"],
                 "allergens": ["gluten", "eggs"], "diets": ["vegan"],
                 "ciqual": (9815, "Pâtes fraîches, aux oeufs, crues", 283.0, 10.1, 53.8, 2.54, 1.87, 0.49, 3.17, 0.35)},
    "aneth": {"name": "Aneth", "category": "epices_herbes", "dim": "mass", "density": None, "piece": None,
              "aliases": ["aneth", "aneth frais"], "allergens": [], "diets": [],
              "ciqual": (11093, "Aneth, frais", 48.2, 3.93, 3.9, 1.2, 1.1, 0.34, 3.5, 0.15)},
    "biere": {"name": "Bière", "category": "condiments", "dim": "volume", "density": 1.01, "piece": None,
              "aliases": ["biere", "biere blonde", "biere ambree", "biere brune"],
              "allergens": ["gluten"], "diets": [],
              "ciqual": (5001, "Bière \"coeur de marché\" (4-5° alcool)", 39.0, 0.39, 3.12, 0.05, 0.0, 0.0, 0.0, 0.0047)},
}

EXTRA = """
-- Doublon du lot 28 : même plat que pain-perdu-sale-jambon-emmental, déjà au catalogue.
update public.recipes set status = 'archived' where slug = 'pain-perdu-sale-jambon-fromage';

do $$
begin
  if (select count(*) from public.recipes
      where slug = 'pain-perdu-sale-jambon-fromage' and status = 'archived') <> 1 then
    raise exception 'Pain perdu salé du lot 28 introuvable.';
  end if;
end;
$$;
"""

if __name__ == "__main__":
    run(lot=30, migration="0123", ordinal="trentième",
        summary="plats inspirés de plats traiteur",
        proteins="de 14 à 63 g de protéines par part",
        new_ingredients=NEW)
    sys.stdout.write(EXTRA)
