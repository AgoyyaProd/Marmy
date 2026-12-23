"""Trente-deuxième lot de recettes originales (D7) : génère la migration 0126.

Boissons pour la nouvelle case du menu (0125, tag « boisson ») et quelques douceurs, inspirées
d'idées proposées par le foyer, écrites ici sans reprendre leurs quantités, étapes ni textes.
Les boissons déjà au catalogue (smoothies, milkshake, chocolat chaud) reçoivent le tag.
Un ingrédient ajouté :
- pastèque : valeurs Ciqual de la « pastèque, chair sans peau, sans pépins, crue » ; pas
  d'allergène. Prix : aucune source vérifiée, saisie manuelle uniquement.

Usage : python3 scripts/generate-recipes-lot32.py > supabase/migrations/20261223000126_recipes_lot32_boissons.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

# Valeurs Ciqual : code, nom, kcal, protéines, glucides, sucres, lipides, AG saturés, fibres,
# sel (pour 100 g).
NEW = {
    "pasteque": {"name": "Pastèque", "category": "fruits", "dim": "mass", "density": None, "piece": None,
                 "aliases": ["pasteque", "pasteques", "melon d eau"], "allergens": [], "diets": [],
                 "ciqual": (13036, "Pastèque, chair sans peau, sans pépins, crue", 35.4, 0.69, 8.33, 7.9, 0, 0, 0.5, 0)},
}

# Boissons déjà au catalogue : elles entrent dans la case boisson.
EXISTING = ["smoothie-fraise-fromage-blanc-avoine", "milkshake-banane-cacahuete",
            "smoothie-myrtilles-chia-cannelle", "smoothie-pomme-cannelle-vanille",
            "chocolat-chaud-cacao-maison"]

EXTRA = f"""
-- Boissons déjà au catalogue : elles entrent aussi dans la case boisson.
update public.recipes set tags = array_append(tags, 'boisson')
where slug in ({", ".join(f"'{s}'" for s in EXISTING)}) and not ('boisson' = any(tags));

do $$
begin
  if (select count(*) from public.recipes
      where 'boisson' = any(tags) and slug in ({", ".join(f"'{s}'" for s in EXISTING)})) <> {len(EXISTING)} then
    raise exception 'Boissons existantes introuvables.';
  end if;
end;
$$;
"""

if __name__ == "__main__":
    run(lot=32, migration="0126", ordinal="trente-deuxième",
        summary="boissons et douceurs",
        proteins="de 0 à 10 g de protéines par part (boissons)",
        new_ingredients=NEW)
    sys.stdout.write(EXTRA)
