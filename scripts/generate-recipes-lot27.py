"""Vingt-septième lot de recettes originales (D7) : génère la migration 0110.

Boucherie : 22 morceaux ajoutés au référentiel (valeurs Ciqual 2025 « cru », prix saisis par
le foyer) et 31 recettes, dont les produits de boucherie les moins servis (poulet entier,
merguez, saucisses). Les morceaux à braiser ou à griller sont des variantes des produits
existants (0017) : le stock d'un paleron compte pour un bœuf bourguignon, celui d'une bavette
pour une recette de steak (l'échine reste le « pavé de porc sans os » existant). Aucun poids à la pièce : tout est compté au poids (le poids d'une
côtelette ou d'une escalope varie trop).

Usage : python3 scripts/generate-recipes-lot27.py > supabase/migrations/20261204000110_recipes_lot27_boucherie.sql
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recipes_lot import run  # noqa: E402

MEAT = ["pescetarian", "vegan", "vegetarian"]
PORK = MEAT + ["no_pork"]


def cut(name, aliases, ciqual, diets=MEAT):
    return {"name": name, "category": "viandes", "dim": "mass", "density": None, "piece": None,
            "aliases": aliases, "allergens": [], "diets": diets, "ciqual": ciqual}


# slug : (morceau, parent éventuel). Valeurs Ciqual : code, nom, kcal, protéines, glucides,
# sucres, lipides, AG saturés, fibres, sel (pour 100 g ; « traces » comptées 0, « - » null).
NEW = {
    "boeuf-paleron": cut("Paleron de bœuf", ["paleron", "paleron de boeuf", "macreuse"],
                         (6270, "Boeuf, paleron cru", 144.0, 21.2, 0.0, 0.0, 6.54, 2.59, 0.0, 0.12)),
    "boeuf-joue": cut("Joue de bœuf", ["joue de boeuf", "joues de boeuf"],
                      (6140, "Boeuf, joue crue", 136.0, 22.3, 0.4, 0.0, 5.02, 1.81, 0.0, 0.18)),
    # Jarret cru : énergie absente de Ciqual (« - ») ; valeurs de la catégorie « à bourguignon
    # ou pot-au-feu, cru », qui regroupe ces morceaux à braiser.
    "boeuf-jarret": cut("Jarret de bœuf", ["jarret de boeuf", "gite de boeuf"],
                        (6231, "Boeuf, à bourguignon ou pot-au-feu, cru", 164.0, 24.0, 0.0, 0.0, 7.5, 2.7, 0.0, 0.1)),
    "boeuf-plat-cotes": cut("Plat de côtes de bœuf", ["plat de cotes", "plat de cote de boeuf", "short ribs"],
                            (6122, "Boeuf, plat de côtes cru", 287.0, 18.4, 0.0, 0.0, 23.7, 10.6, 0.0, 0.12)),
    "boeuf-entrecote": cut("Entrecôte", ["entrecote", "entrecote de boeuf", "cote de boeuf"],
                           (6103, "Boeuf, entrecôte crue", 231.0, 19.4, 0.0, 0.0, 17.1, 8.07, 0.0, 0.075)),
    "boeuf-rumsteck": cut("Rumsteck", ["rumsteck", "romsteck", "pave de rumsteck"],
                          (6206, "Boeuf, rumsteck cru", 118.0, 23.5, 0.4, 0.0, 2.5, 0.78, 0.0, 0.14)),
    "boeuf-bavette": cut("Bavette de bœuf", ["bavette", "bavette d'aloyau", "onglet", "hampe"],
                         (6212, "Boeuf, bavette d'aloyau crue", 133.0, 20.4, 0.0, 0.0, 5.67, 2.2, 0.0, 0.085)),
    "porc-epaule": cut("Épaule de porc", ["epaule de porc", "palette de porc"],
                       (28001, "Porc, épaule crue", 178.0, 18.9, 0.38, 0.0, 11.2, 4.41, 0.0, 0.12), PORK),
    "porc-roti": cut("Rôti de porc", ["roti de porc", "roti de porc dans le filet"],
                     (28300, "Porc, rôti cru", 153.0, 22.3, 0.5, 0.0, 6.86, 2.84, 0.0, 0.1), PORK),
    "porc-travers": cut("Travers de porc", ["travers de porc", "ribs", "ribs de porc", "travers"],
                        (28400, "Porc, travers cru", 237.0, 18.0, 0.6, 0.0, 18.0, 7.16, 0.0, 0.12), PORK),
    "porc-poitrine": cut("Poitrine de porc", ["poitrine de porc", "poitrine fraiche", "poitrine"],
                         (28002, "Porc, poitrine crue", 253.0, 17.0, 0.0, 0.0, 20.5, 7.89, 0.0, 0.14), PORK),
    "veau-escalope": cut("Escalope de veau", ["escalope de veau", "escalopes de veau"],
                         (6521, "Veau, escalope crue", 114.0, 20.5, 0.58, 0.0, 3.28, 0.83, 0.0, 0.097)),
    "veau-jarret": cut("Jarret de veau", ["jarret de veau", "osso buco", "osso-buco"],
                       (6583, "Veau, jarret cru", 118.0, 21.3, 0.0, 0.0, 3.66, 1.11, 0.0, 0.21)),
    "agneau-gigot": cut("Gigot d'agneau", ["gigot", "gigot d'agneau", "souris d'agneau"],
                        (21502, "Agneau, gigot cru", 128.0, 20.0, 0.48, 0.0, 5.13, 1.97, 0.0, 0.12)),
    "agneau-cotelette": cut("Côtelettes d'agneau", ["cotelettes d'agneau", "cotelette d'agneau", "cotes d'agneau"],
                            (21500, "Agneau, côtelette crue", 333.0, 15.4, 0.0, 0.0, 30.1, 14.0, 0.0, 0.17)),
    "agneau-collier": cut("Collier d'agneau", ["collier d'agneau", "agneau pour navarin"],
                          (21514, "Agneau, collier cru", 195.0, 18.0, 0.0, 0.0, 13.7, 5.79, 0.0, 0.2)),
    "canard-magret": cut("Magret de canard", ["magret", "magret de canard"],
                         (36206, "Canard, magret cru", 337.0, 17.9, 0.1, 0.1, 29.4, 8.95, 0.0, 0.21)),
    "canard-cuisse": cut("Cuisse de canard", ["cuisse de canard", "cuisses de canard"],
                         (36203, "Canard, cuisse avec peau, sans os, crue", 104.0, 18.7, 0.3, None, 3.1, 1.05, 0.0, 0.26)),
    "lapin": cut("Lapin", ["lapin", "lapin decoupe", "cuisse de lapin", "rable de lapin"],
                 (34001, "Lapin, viande crue", 188.0, 20.4, 0.58, 0.0, 11.6, 4.74, 0.0, 0.14)),
    "foie-volaille": cut("Foies de volaille", ["foies de volaille", "foie de volaille", "foies de poulet"],
                         (40108, "Foie, volaille, cru", 134.0, 21.5, 1.25, 0.0, 4.75, 1.5, 0.0, 0.22)),
    "poulet-pilon": cut("Pilons de poulet", ["pilons de poulet", "pilon de poulet", "pilons"],
                        (36022, "Poulet, pilon cru", 155.0, 18.1, 0.0, 0.0, 9.2, 2.46, 0.0, 0.27)),
    "poulet-haut-cuisse": cut("Hauts de cuisse de poulet", ["hauts de cuisse", "haut de cuisse de poulet",
                                                            "hauts de cuisse de poulet desosses"],
                              (36019, "Poulet, haut de cuisse, viande crue", 116.0, 19.7, 0.0, 0.0, 4.12, 1.1, 0.0, 0.24)),
}

# Variantes (enfant → parent) : le stock de l'enfant compte pour les recettes du parent.
PARENTS = {
    "boeuf-paleron": "boeuf-bourguignon", "boeuf-joue": "boeuf-bourguignon",
    "boeuf-jarret": "boeuf-bourguignon", "boeuf-plat-cotes": "boeuf-bourguignon",
    "boeuf-entrecote": "boeuf-steak", "boeuf-rumsteck": "boeuf-steak", "boeuf-bavette": "boeuf-steak",
    "porc-epaule": "porc", "porc-roti": "porc",
    "veau-jarret": "veau",
    "agneau-gigot": "agneau", "agneau-collier": "agneau",
}

EXTRA = f"""
-- Variantes : un morceau à braiser compte pour le bœuf à mijoter (pot-au-feu, bourguignon…),
-- un morceau à griller pour le steak, l'échine ou l'épaule pour le porc, le jarret pour le
-- veau, le gigot ou le collier pour l'agneau (voir 0017).
update public.ingredients c set parent_id = p.id
from (values
{",\n".join(f"  ('{c}', '{p}')" for c, p in PARENTS.items())}
) as v(child, parent)
join public.ingredients p on p.slug = v.parent
where c.slug = v.child;

-- Les noms des nouveaux morceaux désignaient jusqu'ici un produit voisin (« rumsteck » → steak,
-- « escalope de veau » → veau…) : ils pointent désormais vers le morceau lui-même.
update public.ingredient_aliases a set ingredient_id = i.id
from public.ingredients i
where i.slug in ({", ".join(f"'{s}'" for s in NEW)})
  and a.alias_normalized = public.normalize_alias(i.name);

do $$
begin
  if (select count(*) from public.ingredients
      where slug in ({", ".join(f"'{c}'" for c in PARENTS)}) and parent_id is not null) <> {len(PARENTS)} then
    raise exception 'Morceaux de boucherie non rattachés à leur famille.';
  end if;
end;
$$;
"""

if __name__ == "__main__":
    run(lot=27, migration="0110", ordinal="vingt-septième",
        summary="boucherie : nouveaux morceaux et recettes pour les produits peu servis",
        new_ingredients=NEW)
    sys.stdout.write(EXTRA)
