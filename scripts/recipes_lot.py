"""Générateur commun des lots de recettes originales (D7), à partir du lot 17.

Chaque lot a son fichier de données (scripts/data/recipes-lotN.py, appels à recipe(...)) et
un petit script scripts/generate-recipes-lotN.py qui appelle run(...) avec le numéro de
migration, l'ordinal et le thème. Pour un nouveau lot : copier le script du lot précédent et
changer ces trois valeurs ; compléter LATER si une migration a ajouté des ingrédients.
Le fichier généré n'est jamais édité une fois appliqué.
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name, path):
    # Cache : chaque générateur charge tous les lots précédents ; sans lui, le coût double à
    # chaque lot. Les modules mis en cache sont aussi réutilisés par les générateurs chargés.
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


lot1 = load("lot1", "scripts/generate-recipes-migration.py")
lot2 = load("lot2", "scripts/generate-recipes-lot2.py")
lot5 = load("lot5", "scripts/generate-recipes-lot5.py")


def existing_slugs(lot):
    """Slugs déjà publiés : lus directement dans les fichiers de données des lots 2 à lot-1,
    sans recharger leurs générateurs (qui rechargent chacun tous les précédents)."""
    return {r["slug"] for r in lot1.R} | {
        m.group(1)
        for n in range(2, lot)
        for m in re.finditer(r'^recipe\("([a-z0-9-]+)"',
                             (ROOT / f"scripts/data/recipes-lot{n}.py").read_text(encoding="utf-8"), re.M)
    } | {
        # Slugs donnés par les corrections de recettes publiées (scripts/recipes_fix.py).
        m.group(1)
        for p in sorted((ROOT / "scripts/data").glob("recipes-fix*.py"))
        for m in re.finditer(r'^recipe\("([a-z0-9-]+)"', p.read_text(encoding="utf-8"), re.M)
    }
TAGS = lot1.TAGS | {"boulangerie", "monde", "express", "anti-gaspi", "lunch-box", "peu-de-vaisselle",
                    "flemme", "sale", "boisson"}

# Ingrédients ajoutés après les premiers lots (migrations 0040 et suivantes) : à compléter ici
# quand une migration en ajoute. Sert seulement à valider les lignes des recettes.
LATER = {
    "chevreau": {"dim": "mass", "density": False, "piece": False},
    "poulpe": {"dim": "mass", "density": False, "piece": False},
    "palourde": {"dim": "mass", "density": False, "piece": False},
    "vermicelle-patate-douce": {"dim": "mass", "density": False, "piece": False},
    "feuille-combava": {"dim": "mass", "density": False, "piece": False},
    "galanga": {"dim": "mass", "density": False, "piece": False},
    "smen": {"dim": "mass", "density": False, "piece": False},
    "poudre-massale": {"dim": "mass", "density": False, "piece": False},
    "pate-crevette": {"dim": "mass", "density": False, "piece": False},
    "guascas": {"dim": "mass", "density": False, "piece": False},
    "ginseng": {"dim": "mass", "density": False, "piece": False},
    "jujube": {"dim": "mass", "density": False, "piece": False},
    "rhum": {"dim": "volume", "density": True, "piece": False},
    "kecap-manis": {"dim": "mass", "density": False, "piece": False},
    "riz-gluant": {"dim": "mass", "density": False, "piece": False},
    "citron-confit": {"dim": "mass", "density": False, "piece": False},
    "pate-aji-amarillo": {"dim": "mass", "density": False, "piece": False},
    "citronnelle": {"dim": "mass", "density": False, "piece": False},
    "eau-fleur-oranger": {"dim": "mass", "density": False, "piece": False},
    "crabe": {"dim": "mass", "density": False, "piece": False},
    "maquereau-fume": {"dim": "mass", "density": False, "piece": False},
    "niebe": {"dim": "mass", "density": False, "piece": False},
    "pois-angole": {"dim": "mass", "density": False, "piece": False},
    "attieke": {"dim": "mass", "density": False, "piece": False},
    "mil": {"dim": "mass", "density": False, "piece": False},
    "lait-caille": {"dim": "mass", "density": False, "piece": False},
    "huile-palme-rouge": {"dim": "mass", "density": False, "piece": False},
    "confiture-goyave": {"dim": "mass", "density": False, "piece": False},
    "graine-moutarde": {"dim": "mass", "density": False, "piece": False},
    "feuille-dachine": {"dim": "mass", "density": False, "piece": False},
    "feuille-ndole": {"dim": "mass", "density": False, "piece": False},
    "feuille-manioc": {"dim": "mass", "density": False, "piece": False},
    "bredes-mafane": {"dim": "mass", "density": False, "piece": False},
    "bois-inde": {"dim": "mass", "density": False, "piece": False},
    "poudre-colombo": {"dim": "mass", "density": False, "piece": False},
    "berbere": {"dim": "mass", "density": False, "piece": False},
    "injera": {"dim": "mass", "density": False, "piece": False},
    "porc-demi-sel": {"dim": "mass", "density": False, "piece": False},
    "orge-perle": {"dim": "mass", "density": False, "piece": False},
    "chilisas": {"dim": "mass", "density": False, "piece": False},
    "andouille-cajun": {"dim": "mass", "density": False, "piece": False},
    "haddock": {"dim": "mass", "density": False, "piece": False},
    "biscuit-graham": {"dim": "mass", "density": False, "piece": False},
    "provolone": {"dim": "mass", "density": False, "piece": False},
    "babeurre": {"dim": "volume", "density": True, "piece": False},
    "sauce-piquante": {"dim": "mass", "density": False, "piece": False},
    "grits": {"dim": "mass", "density": False, "piece": False},
    "piment-choricero": {"dim": "mass", "density": False, "piece": False},
    "grelos": {"dim": "mass", "density": False, "piece": False},
    "pain-epices": {"dim": "mass", "density": False, "piece": False},
    "fecule-pdt": {"dim": "mass", "density": False, "piece": False},
    "boudin-noir": {"dim": "mass", "density": False, "piece": False},
    "mousseron": {"dim": "mass", "density": False, "piece": False},
    "carpe": {"dim": "mass", "density": False, "piece": False},
    "bonite": {"dim": "mass", "density": False, "piece": False},
    "carvi": {"dim": "mass", "density": False, "piece": False},
    "choucroute": {"dim": "mass", "density": False, "piece": False},
    "safran": {"dim": "mass", "density": False, "piece": False},
    "requeson": {"dim": "mass", "density": False, "piece": False},
    "confiture-airelle": {"dim": "mass", "density": False, "piece": False},
    "pain-seigle": {"dim": "mass", "density": False, "piece": False},
    "pate-filo": {"dim": "mass", "density": False, "piece": False},
    "tvorog": {"dim": "mass", "density": False, "piece": False},
    "kasar": {"dim": "mass", "density": False, "piece": False},
    "citron-seche": {"dim": "mass", "density": False, "piece": False},
    "fenugrec-feuille": {"dim": "mass", "density": False, "piece": False},
    "sumac": {"dim": "mass", "density": False, "piece": False},
    "chipotle-adobo": {"dim": "mass", "density": False, "piece": False},
    "piment-guajillo": {"dim": "mass", "density": False, "piece": False},
    "piment-ancho": {"dim": "mass", "density": False, "piece": False},
    "piloncillo": {"dim": "mass", "density": False, "piece": False},
    "piment-poblano": {"dim": "mass", "density": False, "piece": False},
    "tomatille": {"dim": "mass", "density": False, "piece": False},
    "pate-achiote": {"dim": "mass", "density": False, "piece": False},
    "queso-oaxaca": {"dim": "mass", "density": False, "piece": False},
    "queso-fresco": {"dim": "mass", "density": False, "piece": False},
    "mais-pozole": {"dim": "mass", "density": False, "piece": False},
    "masa-harina": {"dim": "mass", "density": False, "piece": False},
    "tortilla-mais": {"dim": "mass", "density": False, "piece": False},
    "salsa-lizano": {"dim": "mass", "density": False, "piece": False},
    "boeuf-carne-seca": {"dim": "mass", "density": False, "piece": False},
    "clou-girofle": {"dim": "mass", "density": False, "piece": False},
    "origan": {"dim": "mass", "density": False, "piece": False},
    "anis-etoile": {"dim": "mass", "density": False, "piece": False},
    "poivre-sichuan": {"dim": "mass", "density": False, "piece": False},
    "vin-shaoxing": {"dim": "mass", "density": False, "piece": False},
    "doubanjiang": {"dim": "mass", "density": False, "piece": False},
    "doenjang": {"dim": "mass", "density": False, "piece": False},
    "mirin": {"dim": "mass", "density": False, "piece": False},
    "sake": {"dim": "volume", "density": True, "piece": False},
    "dashi": {"dim": "mass", "density": False, "piece": False},
    "panko": {"dim": "mass", "density": False, "piece": False},
    "haricot-azuki": {"dim": "mass", "density": False, "piece": False},
    "lentille-urad": {"dim": "mass", "density": False, "piece": False},
    "noix-cajou": {"dim": "mass", "density": False, "piece": False},
    "cardamome": {"dim": "mass", "density": False, "piece": False},
    "tahin": {"dim": "mass", "density": False, "piece": False},
    "marsala": {"dim": "volume", "density": True, "piece": False},
    "pignon": {"dim": "mass", "density": False, "piece": False},
    "romarin": {"dim": "mass", "density": False, "piece": False},
    "biscuit-cuillere": {"dim": "mass", "density": False, "piece": False},
    "amaretti": {"dim": "mass", "density": False, "piece": False},
    "cafe": {"dim": "volume", "density": True, "piece": False},
    "glace-vanille": {"dim": "mass", "density": False, "piece": False},
    "gelatine": {"dim": "mass", "density": False, "piece": False},
    "confiture-cerise": {"dim": "mass", "density": False, "piece": False},
    "confiture-lait": {"dim": "mass", "density": False, "piece": False},
    "confiture-framboise": {"dim": "mass", "density": False, "piece": False},
    "porc-roti": {"dim": "mass", "density": False, "piece": False},
    "confiture-peche": {"dim": "mass", "density": False, "piece": False},
    "boeuf-entrecote": {"dim": "mass", "density": False, "piece": False},
    "nori": {"dim": "count", "density": False, "piece": True},
    "datte": {"dim": "mass", "density": False, "piece": False},
    "feve": {"dim": "mass", "density": False, "piece": False},
    "agneau-gigot": {"dim": "mass", "density": False, "piece": False},
    "haricot-noir": {"dim": "mass", "density": False, "piece": False},
    "farine-manioc": {"dim": "mass", "density": False, "piece": False},
    "canard-cuisse": {"dim": "mass", "density": False, "piece": False},
    "confiture-fraise": {"dim": "mass", "density": False, "piece": False},
    "confiture-myrtille": {"dim": "mass", "density": False, "piece": False},
    "sarrasin": {"dim": "mass", "density": False, "piece": False},
    "lapin": {"dim": "mass", "density": False, "piece": False},
    "sardine": {"dim": "mass", "density": False, "piece": False},
    "manioc": {"dim": "mass", "density": False, "piece": False},
    "poudre-amande": {"dim": "mass", "density": False, "piece": False},
    "lait-concentre-sucre": {"dim": "mass", "density": False, "piece": False},
    "feuille-riz": {"dim": "count", "density": False, "piece": True},
    "noix-coco-rapee": {"dim": "mass", "density": False, "piece": False},
    "chou-chinois": {"dim": "mass", "density": False, "piece": False},
    "kimchi": {"dim": "mass", "density": False, "piece": False},
    "gochujang": {"dim": "mass", "density": False, "piece": False},
    "porc-travers": {"dim": "mass", "density": False, "piece": False},
    "boeuf-jarret": {"dim": "mass", "density": False, "piece": False},
    "morue": {"dim": "mass", "density": False, "piece": False},
    "christophine": {"dim": "count", "density": False, "piece": True},
    "encornet": {"dim": "mass", "density": False, "piece": False},
    "saucisse-fumee": {"dim": "count", "density": False, "piece": True},
    "aneth": {"dim": "mass", "density": False, "piece": False},
    "veau-escalope": {"dim": "mass", "density": False, "piece": False},
    "banane-plantain": {"dim": "count", "density": False, "piece": True},
    "gombo": {"dim": "mass", "density": False, "piece": False},
    "agneau-collier": {"dim": "mass", "density": False, "piece": False},
    "agneau-cotelette": {"dim": "mass", "density": False, "piece": False},
    "vermicelle-soja": {"dim": "mass", "density": False, "piece": False},
    "porc-epaule": {"dim": "mass", "density": False, "piece": False},
    "boeuf-paleron": {"dim": "mass", "density": False, "piece": False},
    "boeuf-plat-cotes": {"dim": "mass", "density": False, "piece": False},
    "spaetzle": {"dim": "mass", "density": False, "piece": False},
    "gelee-groseille": {"dim": "mass", "density": False, "piece": False},
    "confiture-abricot": {"dim": "mass", "density": False, "piece": False},
    "biere": {"dim": "volume", "density": True, "piece": False},
    "poulet-haut-cuisse": {"dim": "mass", "density": False, "piece": False},
    "porc-poitrine": {"dim": "mass", "density": False, "piece": False},
    "boeuf-rumsteck": {"dim": "mass", "density": False, "piece": False},
    "riz-jasmin": {"dim": "mass", "density": False, "piece": False},
    "farine-pain": {"dim": "mass", "density": False, "piece": False},
    "farine-bise": {"dim": "mass", "density": False, "piece": False},
    "farine-semi-complete": {"dim": "mass", "density": False, "piece": False},
    "farine-complete": {"dim": "mass", "density": False, "piece": False},
    "farine-levure": {"dim": "mass", "density": False, "piece": False},
    "farine-seigle": {"dim": "mass", "density": False, "piece": False},
    "farine-epeautre": {"dim": "mass", "density": False, "piece": False},
    "farine-orge": {"dim": "mass", "density": False, "piece": False},
    "farine-sarrasin": {"dim": "mass", "density": False, "piece": False},
    "farine-mais": {"dim": "mass", "density": False, "piece": False},
    "farine-riz": {"dim": "mass", "density": False, "piece": False},
    "farine-millet": {"dim": "mass", "density": False, "piece": False},
    "farine-pois-chiche": {"dim": "mass", "density": False, "piece": False},
    "farine-chataigne": {"dim": "mass", "density": False, "piece": False},
    "farine-soja": {"dim": "mass", "density": False, "piece": False},
    "pesto-rosso": {"dim": "mass", "density": False, "piece": False},
    "jus-citron": {"dim": "volume", "density": True, "piece": False},
    "jus-citron-vert": {"dim": "volume", "density": True, "piece": False},
    "cacahuete-grillee": {"dim": "mass", "density": False, "piece": False},
    "fromage-frais": {"dim": "mass", "density": False, "piece": False},
    "sauce-teriyaki": {"dim": "volume", "density": True, "piece": False},
    "tomate-sechee": {"dim": "mass", "density": False, "piece": False},
    "sauce-huitre": {"dim": "volume", "density": True, "piece": False},
    "nuoc-mam": {"dim": "volume", "density": True, "piece": False},
    "miso": {"dim": "mass", "density": False, "piece": False},
    "nouilles-oeufs": {"dim": "mass", "density": False, "piece": False},
    "pak-choi": {"dim": "mass", "density": False, "piece": False},
    "pousse-soja": {"dim": "mass", "density": False, "piece": False},
    "camembert": {"dim": "mass", "density": False, "piece": False},
    "brie": {"dim": "mass", "density": False, "piece": False},
    "maroilles": {"dim": "mass", "density": False, "piece": False},
    "munster": {"dim": "mass", "density": False, "piece": False},
    "reblochon": {"dim": "mass", "density": False, "piece": False},
    "mont-d-or": {"dim": "mass", "density": False, "piece": False},
    "roquefort": {"dim": "mass", "density": False, "piece": False},
    "fourme-ambert": {"dim": "mass", "density": False, "piece": False},
    "gorgonzola": {"dim": "mass", "density": False, "piece": False},
    "raclette": {"dim": "mass", "density": False, "piece": False},
    "beaufort": {"dim": "mass", "density": False, "piece": False},
    "gruyere": {"dim": "mass", "density": False, "piece": False},
    "cantal": {"dim": "mass", "density": False, "piece": False},
    "tomme-savoie": {"dim": "mass", "density": False, "piece": False},
    "saint-nectaire": {"dim": "mass", "density": False, "piece": False},
    "morbier": {"dim": "mass", "density": False, "piece": False},
    "gouda": {"dim": "mass", "density": False, "piece": False},
    "mimolette": {"dim": "mass", "density": False, "piece": False},
    "pecorino": {"dim": "mass", "density": False, "piece": False},
    "burrata": {"dim": "mass", "density": False, "piece": False},
    "mascarpone": {"dim": "mass", "density": False, "piece": False},
    "pain-bretzel": {"dim": "mass", "density": False, "piece": False},
    "blanc-dinde": {"dim": "mass", "density": False, "piece": False},
    "roquette": {"dim": "mass", "density": False, "piece": False},
    "creme": {"dim": "volume", "density": True, "piece": False},
    "bouillon-boeuf": {"dim": "count", "density": False, "piece": True},
    "porc": {"dim": "mass", "density": False, "piece": False},
    # Lot 24 (0088) : produits « raccourcis » des recettes de la flemme.
    **{slug: {"dim": "mass", "density": False, "piece": False} for slug in (
        "palet-legumes", "melange-legumes", "legumes-wok", "epinard-galets",
        "haricot-vert-surgele", "legumes-couscous", "legumes-ratatouille",
        "poisson-blanc-surgele", "falafel", "lentille-boite", "carotte-rapee", "houmous",
        # Lot 25 (0089) : produits express et protéines prêtes.
        "puree-flocons", "riz-cuit-sachet", "pdt-vapeur", "pates-fraiches", "raviolis-frais",
        "poulet-cuit", "maquereau-boite", "boulettes-vegetales", "petits-pois-carottes")},
    # Tickets de caisse (0114) : vendu à la pièce.
    "muffin-anglais": {"dim": "count", "density": False, "piece": True},
    "fromage-frais-ail-fines-herbes": {"dim": "mass", "density": False, "piece": False},
    "graine-chia": {"dim": "mass", "density": False, "piece": False},
}


def read_lot(lot):
    """Recettes du fichier de données d'un lot (appels à recipe(...))."""
    rows = []

    def recipe(slug, title, description, servings, prep, cook, tags, ingredients, steps, storage,
               rest=0):
        # rest : temps d'attente (pousse, repos au frais), en minutes ; 0 pour la plupart.
        rows.append(dict(slug=slug, title=title, description=description, servings=servings,
                         prep=prep, cook=cook, tags=tags, ingredients=ingredients, steps=steps,
                         storage=storage, rest=rest))

    exec((ROOT / f"scripts/data/recipes-lot{lot}.py").read_text(encoding="utf-8"),
         {"recipe": recipe})
    return rows


def num(v):
    return "null" if v is None else repr(v)


def new_ingredient_sql(q, NEW_INGREDIENTS):
    ings, aliases, allergens, sources, nutrition, off = [], [], [], [], [], []
    CIQ = {k: m for k, m in NEW_INGREDIENTS.items() if "ciqual" in m}
    for slug, n in NEW_INGREDIENTS.items():
        ings.append(f"  ({q(slug)}, {q(n['name'])}, {q(n['category'])}, {q(n['dim'])}, {num(n['density'])}, {num(n['piece'])})")
        aliases += [f"  ({q(a)}, {q(slug)})" for a in n["aliases"]]
        allergens += [f"  ({q(slug)}, {q(a)})" for a in n["allergens"]]
        sources.append(f"  ({q(slug)})")
        if n.get("no_nutrition"):
            # Ni Ciqual ni assez de produits Open Food Facts : pas compté dans les valeurs
            # nutritionnelles plutôt qu'estimé (comme les tomates séchées, 0064).
            continue
        if "off" in n:
            # Absent de Ciqual : médiane Open Food Facts (0137), avec sa note de provenance.
            *vals, note = n["off"]
            off.append(f"  ({q(slug)}, " + ", ".join(num(v) for v in vals) + f", {q(note)})")
            continue
        code, name, *vals = n["ciqual"]
        # Une colonne entièrement nulle n'a pas de type dans un VALUES : on la type.
        typed = [all(m["ciqual"][2 + k] is None for m in CIQ.values()) for k in range(len(vals))]
        nutrition.append(f"  ({q(slug)}, {code}, {q(name)}, "
                         + ", ".join("null::numeric" if v is None and t else num(v) for v, t in zip(vals, typed)) + ")")
    out = [
        "-- Nouveaux ingrédients du référentiel.",
        "insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,",
        "  piece_weight_g, is_validated)",
        "select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true",
        "from (values",
        ",\n".join(ings),
        ") as v(slug, name, category, dimension, density, piece);",
        "",
        "insert into public.ingredient_aliases (alias_normalized, ingredient_id)",
        "select public.normalize_alias(v.alias), i.id from (values",
        ",\n".join(aliases),
        ") as v(alias, slug) join public.ingredients i on i.slug = v.slug",
        "on conflict do nothing;",
        "",
    ]
    frozen = [slug for slug, n in NEW_INGREDIENTS.items() if n.get("frozen")]
    if frozen:
        out += [
            "-- Vendus au rayon surgelés : rangés à part sur la liste de courses, au congélateur.",
            "update public.ingredients set is_frozen = true where slug in ("
            + ", ".join(q(s) for s in frozen) + ");",
            "",
        ]
    diets = [(slug, d) for slug, n in NEW_INGREDIENTS.items() for d in n.get("diets", [])]
    if diets:
        out += [
            "insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)",
            "select i.id, v.diet from (values",
            ",\n".join(f"  ({q(s)}, {q(d)})" for s, d in diets),
            ") as v(slug, diet) join public.ingredients i on i.slug = v.slug;",
            "",
        ]
    if allergens:
        out += [
            "insert into public.ingredient_allergens (ingredient_id, allergen_code)",
            "select i.id, v.allergen from (values",
            ",\n".join(allergens),
            ") as v(slug, allergen) join public.ingredients i on i.slug = v.slug;",
            "",
        ]
    priced = {k: v["price"] for k, v in NEW_INGREDIENTS.items() if v.get("price")}
    if not priced:
        out += [
            "-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.",
            "insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)",
            "select i.id, 'none', array[]::text[], false from (values",
            ",\n".join(sources),
            ") as v(slug) join public.ingredients i on i.slug = v.slug;",
            "",
        ]
    else:
        rows = []
        for slug in NEW_INGREDIENTS:
            kind, tags, approx = priced.get(slug, ("none", [], False))
            arr = ", ".join(q(t) for t in tags)
            rows.append(f"  ({q(slug)}, {q(kind)}, array[{arr}]::text[], {'true' if approx else 'false'})")
        out += [
            "-- Prix : catégorie Open Prices vérifiée (relevés en France, hors promotion, 365 jours),",
            "-- sinon saisie manuelle uniquement.",
            "insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)",
            "select i.id, v.kind, v.tags, v.approximate from (values",
            ",\n".join(rows),
            ") as v(slug, kind, tags, approximate) join public.ingredients i on i.slug = v.slug;",
            "",
        ]
    if nutrition:
        out += [
            "-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).",
            "insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,",
            "  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)",
            "select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values",
            ",\n".join(nutrition),
            ") as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)",
            "join public.ingredients i on i.slug = v.slug;",
        ]
    if off:
        out += [
            "",
            "-- Absents de Ciqual : médiane des produits référencés sur Open Food Facts (ODbL), pour 100 g.",
            "insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,",
            "  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)",
            "select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note",
            "from (values",
            ",\n".join(off),
            ") as v(slug, kcal, p, c, s, f, sf, fi, salt, note)",
            "join public.ingredients i on i.slug = v.slug;",
        ]
    return out


def known_ingredients(NEW_INGREDIENTS):
    """Ingrédients du référentiel connus du validateur, plus ceux qu'ajoute la migration."""
    ingredients = {**lot1.load_ingredients(), **lot2.VARIANTS, **LATER}
    for slug, n in lot5.NEW_INGREDIENTS.items():
        ingredients[slug] = {"dim": n["dim"], "density": n["density"] is not None,
                             "piece": n["piece"] is not None}
    for slug, n in NEW_INGREDIENTS.items():
        # Un ingrédient créé par ce lot peut figurer dans LATER, ajouté pour les lots suivants.
        assert slug not in ingredients or slug in LATER, slug
        ingredients[slug] = {"dim": n["dim"], "density": n["density"] is not None,
                             "piece": n["piece"] is not None}
    return ingredients


def build_rows(R, ingredients, seen):
    """Valide les recettes et renvoie les lignes VALUES des recettes, ingrédients et étapes."""
    q = lot1.q
    recipe_rows, ing_rows, step_rows = [], [], []
    for r in R:
        if r["slug"] in seen:
            raise SystemExit(f"recette en double : {r['slug']}")
        seen.add(r["slug"])
        if not set(r["tags"]) <= TAGS:
            raise SystemExit(f"[{r['slug']}] tags inconnus : {set(r['tags']) - TAGS}")
        if not (3 <= len(r["title"]) <= 120 and len(r["description"]) <= 500 and r["steps"]):
            raise SystemExit(f"[{r['slug']}] titre, description ou étapes invalides")
        if not (3 <= len(r["storage"]) <= 500):
            raise SystemExit(f"[{r['slug']}] conseil de conservation invalide")
        if any(not (3 <= len(s) <= 1000) for s in r["steps"]):
            raise SystemExit(f"[{r['slug']}] étape trop courte ou trop longue")
        if "végéta" in r["description"].lower():
            raise SystemExit(f"[{r['slug']}] description : ne pas affirmer de régime")
        used, required = set(), 0
        for pos, line in enumerate(r["ingredients"]):
            slug, qty, unit, note, optional = lot1.parse_line(line, ingredients, r["slug"])
            if slug in used:
                raise SystemExit(f"[{r['slug']}] {slug} présent deux fois")
            used.add(slug)
            required += 0 if optional else 1
            ing_rows.append(f"  ({q(r['slug'])}, {q(slug)}, {qty or 'null'}, {q(unit) if unit else 'null'}, "
                            f"{'true' if optional else 'false'}, {q(note) if note else 'null'}, {pos})")
        if required == 0:
            raise SystemExit(f"[{r['slug']}] aucun ingrédient obligatoire")
        tags = "array[" + ", ".join(q(t) for t in r["tags"]) + "]::text[]"
        recipe_rows.append(f"  ({q(r['slug'])}, {q(r['title'])}, {q(r['description'])}, {q(r['storage'])}, "
                           f"{r['servings']}, {r['prep']}, {r['cook']}, {tags})")
        for i, step in enumerate(r["steps"], start=1):
            step_rows.append(f"  ({q(r['slug'])}, {i}, {q(step)})")

    return recipe_rows, ing_rows, step_rows


def run(lot, migration, ordinal, summary, new_ingredients=None,
        proteins="au moins 20 g de protéines par part"):
    """Écrit sur la sortie standard la migration SQL du lot `lot`.

    `ordinal` : « vingt-troisième » ; `summary` : thème du lot, en minuscules.
    """
    NEW_INGREDIENTS = new_ingredients or {}
    R = read_lot(lot)
    generator = Path(sys.argv[0]).name
    q = lot1.q
    recipe_rows, ing_rows, step_rows = build_rows(R, known_ingredients(NEW_INGREDIENTS), existing_slugs(lot))

    slugs = ", ".join(q(r["slug"]) for r in R)
    out = [
        f"-- {migration} — {ordinal[0].upper()}{ordinal[1:]} lot de recettes du catalogue (publiées et validées) :",
        f"-- {summary}, {proteins} (calcul Ciqual).",
        f"-- Fichier GÉNÉRÉ par scripts/{generator} depuis scripts/data/recipes-lot{lot}.py.",
        "-- Recettes originales (D7). Ne jamais éditer une fois appliqué.",
        f"-- {len(recipe_rows)} recettes, {len(ing_rows)} lignes d'ingrédients, {len(step_rows)} étapes.",
        "",
        *(new_ingredient_sql(q, NEW_INGREDIENTS) + [""] if NEW_INGREDIENTS else []),
        "insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,",
        "  cook_minutes, tags, status, source, source_ref, validated_at)",
        "select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,",
        "  'published', 'curated', 'Marmy — recette originale', now()",
        "from (values",
        ",\n".join(recipe_rows),
        ") as v(slug, title, description, storage, servings, prep, cook, tags);",
        "",
        "insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,",
        "  preparation_note, position)",
        "select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos",
        "from (values",
        ",\n".join(ing_rows),
        ") as v(recipe, ingredient, qty, unit, optional, note, pos)",
        "join public.recipes r on r.slug = v.recipe",
        "join public.ingredients i on i.slug = v.ingredient;",
        "",
        "insert into public.recipe_steps (recipe_id, position, instruction)",
        "select r.id, v.pos, v.instruction",
        "from (values",
        ",\n".join(step_rows),
        ") as v(recipe, pos, instruction)",
        "join public.recipes r on r.slug = v.recipe;",
        "",
        "-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.",
        "do $$",
        "begin",
        "  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id",
        f"      where r.slug in ({slugs})) <> {len(ing_rows)} then",
        f"    raise exception 'Lignes d''ingrédients manquantes dans le {ordinal} lot de recettes.';",
        "  end if;",
        "end;",
        "$$;",
        "",
    ]
    rests = [r for r in R if r.get("rest")]
    if rests:
        out += [
            "-- Temps d'attente (pousse, repos au frais), compté dans la durée totale.",
            "update public.recipes r set rest_minutes = v.rest",
            "from (values",
            ",\n".join(f"  ({q(r['slug'])}, {r['rest']})" for r in rests),
            ") as v(slug, rest)",
            "where r.slug = v.slug;",
            "",
        ]
    sys.stdout.write("\n".join(out))
    print(f"{len(recipe_rows)} recettes, {len(ing_rows)} ingrédients, {len(step_rows)} étapes", file=sys.stderr)

