"""Génère la migration 0162 : catégories Open Prices et valeurs nutritionnelles manquantes.

Prix : chaque catégorie a été vérifiée le 28 décembre 2026 avec les filtres du cron
(relevés en euros faits en France, hors promotion, 365 derniers jours) : au moins trois
relevés utilisables et des produits qui correspondent à l'ingrédient. « ~ » marque une
catégorie approchante (affichée comme telle). Les ingrédients sans catégorie fiable
restent en saisie manuelle.

Nutrition : médiane des produits d'une catégorie Open Food Facts (ODbL, relevée le
28 décembre 2026) quand Ciqual n'a pas l'aliment ou pas son énergie ; Ciqual pour le
piment poblano. Ricotta et câpres : la fiche Ciqual n'a pas d'énergie, elle est remplacée.

Usage : python3 scripts/generate-prix-nutrition-0162.py > supabase/migrations/20261228000162_prix_nutrition_open_food_facts.sql
"""
import re

# slug, type, catégories, approchante
PRICES = [
    ("jus-citron", "product", ["en:lemon-juice"], False),
    ("jus-citron-vert", "product", ["en:lime-juices"], False),
    ("poulet-haut-cuisse", "product", ["en:chicken-thighs"], True),
    ("levure-boulangere", "product", ["en:baker-s-yeast"], True),
    ("nuoc-mam", "product", ["en:nuoc-mam-sauce"], False),
    ("porc-poitrine", "product", ["en:pork-belly"], True),
    ("banane-plantain", "raw", ["en:plantain-bananas"], False),
    ("fromage-frais", "product", ["en:cream-cheeses"], False),
    ("fromage-frais-ail-fines-herbes", "product", ["en:cream-cheeses"], True),
    ("pousse-soja", "product", ["en:sprouted-mung-beans"], True),
    ("haricot-noir", "product", ["en:black-beans"], True),
    ("nouilles-oeufs", "product", ["en:egg-noodles"], True),
    ("saucisse-fumee", "product", ["en:smoked-sausages"], False),
    ("sauce-huitre", "product", ["en:oyster-sauces"], False),
    ("carotte-rapee", "product", ["en:grated-carrots"], False),
    ("beurre-cacahuete", "product", ["en:peanut-butters"], False),
    ("miso", "product", ["en:misos"], False),
    ("lait-concentre-sucre", "product", ["en:evaporated-milks-with-sugar"], False),
    ("tomate-sechee", "product", ["en:dried-tomatoes-in-oil"], False),
    ("kimchi", "product", ["en:kimchi"], False),
    ("riz-cuit-sachet", "product", ["en:precooked-rices"], False),
    ("epinard-galets", "product", ["en:frozen-spinachs"], False),
    ("farine-mais", "product", ["en:cornmeal"], False),
    ("nori", "product", ["en:nori-seaweeds"], False),
    ("roquette", "product", ["en:rocket"], False),
    ("legumes-ratatouille", "product", ["en:frozen-mixed-vegetables"], True),
    ("puree-flocons", "product", ["en:instant-mashed-potatoes"], False),
    ("haricot-vert-surgele", "product", ["en:frozen-green-beans"], False),
    ("melange-legumes", "product", ["en:frozen-mixed-vegetables"], False),
    ("legumes-wok", "product", ["en:frozen-mixed-vegetables"], True),
    ("legumes-couscous", "product", ["en:frozen-mixed-vegetables"], True),
    ("coquillettes", "product", ["fr:coquillettes"], False),
    ("clou-girofle", "product", ["en:cloves"], False),
    ("poudre-amande", "product", ["en:ground-almonds"], False),
    ("datte", "product", ["en:dates"], False),
    ("houmous", "product", ["en:hummus"], False),
    ("sauce-teriyaki", "product", ["en:teriyaki-sauces"], False),
    ("maquereau-boite", "product", ["en:plain-mackerel-fillets"], False),
    ("roquefort", "product", ["en:roquefort-cheeses"], False),
    ("tahin", "product", ["en:tahini"], False),
    ("porc-roti", "product", ["en:pork-roasts"], False),
    ("agneau-gigot", "product", ["en:lamb-leg"], False),
    ("falafel", "product", ["en:falafels"], False),
    ("origan", "product", ["en:oregano"], False),
    ("palet-legumes", "product", ["en:vegetable-patties"], False),
    ("graine-chia", "product", ["en:chia"], False),
    ("pdt-vapeur", "product", ["en:steamed-potatoes"], False),
    ("pates-fraiches", "product", ["en:fresh-egg-pasta"], False),
    ("raviolis-frais", "product", ["en:fresh-ravioli"], False),
    ("lentille-boite", "product", ["en:canned-lentils"], False),
    ("farine-pois-chiche", "product", ["en:chickpea-flours"], False),
    ("munster", "product", ["en:munster"], False),
    ("raclette", "product", ["en:raclette"], False),
    ("gruyere", "product", ["en:gruyere-cheeses"], False),
    ("mascarpone", "product", ["en:mascarpone"], False),
    ("blanc-dinde", "product", ["en:turkey-breasts"], False),
    ("feuille-riz", "product", ["en:rice-paper"], False),
    ("confiture-lait", "product", ["en:milk-jams"], False),
    ("feve", "product", ["en:broad-beans"], True),
    ("pignon", "product", ["en:pine-nuts"], False),
    ("gelatine", "product", ["en:gelatin"], False),
    ("pain-epices", "product", ["en:gingerbreads"], False),
    ("boudin-noir", "product", ["en:sauteed-black-pudding"], False),
    ("maquereau-fume", "product", ["en:smoked-mackerels"], False),
    ("niebe", "product", ["en:black-eyed-peas"], True),
    ("mil", "product", ["en:millet"], False),
    ("poulet-pilon", "product", ["en:chicken-drumsticks"], True),
    ("canard-magret", "product", ["en:duck-breasts"], False),
    ("boeuf-bavette", "product", ["en:beef-flank-steak"], False),
    ("reblochon", "product", ["en:reblochon"], False),
    ("maroilles", "product", ["en:maroilles"], False),
    ("biscuit-cuillere", "product", ["en:sponge-fingers-biscuit"], False),
    ("sarrasin", "product", ["en:buckwheat"], False),
    ("brie", "product", ["en:bries"], False),
    ("muffin-anglais", "product", ["en:english-muffins"], False),
    ("glace-vanille", "product", ["en:vanilla-ice-cream-tubs"], True),
    ("camembert", "product", ["en:camemberts"], False),
    ("gouda", "product", ["en:gouda"], False),
    ("farine-chataigne", "product", ["en:chestnut-flours"], False),
    ("pecorino", "product", ["en:pecorino"], False),
    ("farine-riz", "product", ["en:rice-flours"], False),
    ("farine-sarrasin", "product", ["en:buckwheat-flours"], False),
    ("saint-nectaire", "product", ["en:saint-nectaire"], False),
    ("burrata", "product", ["en:burrata"], False),
    ("cantal", "product", ["en:cantal"], False),
    ("beaufort", "product", ["en:beaufort"], False),
    ("gorgonzola", "product", ["en:gorgonzolas"], False),
    ("fourme-ambert", "product", ["en:fourme-d-ambert-cheese-from-cow-s-milk"], False),
    ("noix-cajou", "product", ["en:cashew-nuts"], False),
    ("cardamome", "product", ["en:cardamom"], False),
    ("mont-d-or", "product", ["en:mont-d-or"], False),
    ("morbier", "product", ["en:morbier"], False),
    ("fecule-pdt", "product", ["en:potato-starches"], False),
    ("carvi", "product", ["en:caraway-seeds"], False),
    ("pain-seigle", "product", ["en:rye-breads"], False),
    ("haddock", "product", ["en:haddock"], False),
    ("babeurre", "product", ["en:buttermilks"], False),
    ("sauce-piquante", "product", ["en:hot-sauces"], True),
]

OFF = "Open Food Facts (ODbL), relevée le 28 décembre 2026"
# slug, kcal, protéines, glucides, sucres, lipides, AG saturés, fibres, sel, note
NUTRITION = [
    ("ciboulette", 31, 2.8, 1.8, 1.6, 0.6, 0.1, 3.5, 0.02,
     f"Médiane de 21 ciboulettes fraîches ou surgelées, {OFF} ; fibres sur 12."),
    ("capre", 29, 2.0, 2.1, 0.1, 0.5, 0.1, 3.1, 5.65,
     f"Médiane de 65 câpres en saumure ou au vinaigre, {OFF} ; Ciqual sans énergie."),
    ("ricotta", 148, 8.0, 3.5, 3.0, 11.0, 7.6, 0.0, 0.38,
     f"Médiane de 93 ricottas, {OFF} ; Ciqual sans énergie."),
    ("tomate-sechee", 194, 3.5, 10.0, 7.5, 13.33, 1.5, 5.9, 2.42,
     f"Médiane de 95 tomates séchées à l'huile, {OFF} ; fibres sur 67."),
    ("pate-curry", 146, 2.8, 12.2, 4.65, 9.35, 1.6, 4.11, 4.8,
     f"Médiane de 98 pâtes de curry, {OFF} ; fibres sur 64."),
    ("feuille-riz", 341, 1.0, 82.1, 0.45, 0.23, 0.1, 0.1, 0.96,
     f"Médiane de 93 galettes de riz à rouleaux, {OFF} ; fibres sur 38."),
    ("anis-etoile", 355, 17.6, 50.0, 0.0, 15.9, 0.59, 15.0, 0.04,
     f"Médiane de 9 badianes, {OFF} ; sucres sur 7, saturés sur 6, fibres sur 4."),
    ("doenjang", 150, 14.0, 17.6, 5.5, 2.5, 0.0, None, 11.0,
     f"Médiane de 9 pâtes doenjang, {OFF} ; fibres trop peu renseignées."),
    ("mousseron", 293, 21.0, 28.0, 2.2, 2.3, 0.4, 22.2, 0.04,
     f"Médiane de 92 champignons séchés (surtout cèpes), {OFF} ; approchant."),
]
CIQUAL = [
    ("piment-poblano", 20151, "Piment, cru", 37.4, 1.87, 5.75, 4.01, 0.44, 0.042, 1.5, 0.023),
]

TAG = re.compile(r"^[a-z]{2}:[a-z0-9]+(-[a-z0-9]+)*$")
slugs = [p[0] for p in PRICES]
assert len(slugs) == len(set(slugs))
for _, kind, tags, _ in PRICES:
    assert kind in {"raw", "product"} and tags and all(TAG.match(t) for t in tags)
for row in NUTRITION:
    assert len(row[-1]) <= 200, row[0]


def q(s):
    return "'" + s.replace("'", "''") + "'"


def num(v):
    return "null" if v is None else repr(float(v))


out = ["-- 0162 — Catégories Open Prices et valeurs nutritionnelles des ingrédients qui n'en avaient pas.",
       "-- Fichier GÉNÉRÉ par scripts/generate-prix-nutrition-0162.py. Ne jamais éditer une fois appliqué.",
       f"-- {len(PRICES)} ingrédients reliés à une catégorie Open Prices vérifiée ; {len(NUTRITION) + len(CIQUAL)} reçoivent des valeurs nutritionnelles.",
       "-- Catégories : taxonomie Open Food Facts (https://world.openfoodfacts.org), licence ODbL.",
       "",
       "update public.ingredient_price_sources s set kind = v.kind, tags = v.tags, approximate = v.approximate",
       "from (values"]
out.append(",\n".join(f"  ({q(s)}, {q(k)}, array[{', '.join(q(t) for t in tags)}]::text[], {'true' if a else 'false'})"
                      for s, k, tags, a in PRICES))
out += [") as v(slug, kind, tags, approximate)",
        "join public.ingredients i on i.slug = v.slug",
        "where s.ingredient_id = i.id and s.kind = 'none';",
        "",
        "do $$",
        "begin",
        f"  if (select count(*) from public.ingredient_price_sources s join public.ingredients i on i.id = s.ingredient_id",
        f"      where s.kind <> 'none' and i.slug in ({', '.join(q(s) for s in slugs)})) <> {len(PRICES)} then",
        "    raise exception 'Correspondance de prix manquante.';",
        "  end if;",
        "end;",
        "$$;",
        "",
        "-- Ricotta et câpres : la fiche Ciqual n'avait pas d'énergie ; remplacée par la médiane Open Food Facts.",
        "update public.ingredient_nutrition n set ciqual_code = null, ciqual_name = null, kcal = v.kcal,",
        "  proteins_g = v.p, carbs_g = v.c, sugars_g = v.s, fat_g = v.f, saturated_fat_g = v.sf, fiber_g = v.fi,",
        "  salt_g = v.salt, source = 'Open Food Facts', note = v.note",
        "from (values"]
upd = [r for r in NUTRITION if r[0] in ("capre", "ricotta")]
ins = [r for r in NUTRITION if r[0] not in ("capre", "ricotta")]


def vals(r):
    return f"  ({q(r[0])}, {', '.join(num(x) for x in r[1:9])}, {q(r[9])})"


out.append(",\n".join(vals(r) for r in upd))
out += [") as v(slug, kcal, p, c, s, f, sf, fi, salt, note)",
        "join public.ingredients i on i.slug = v.slug",
        "where n.ingredient_id = i.id and n.kcal is null;",
        "",
        "-- Absents de Ciqual : médiane des produits d'une catégorie Open Food Facts, pour 100 g.",
        "insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,",
        "  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)",
        "select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note",
        "from (values"]
out.append(",\n".join(vals(r) for r in ins))
out += [") as v(slug, kcal, p, c, s, f, sf, fi, salt, note)",
        "join public.ingredients i on i.slug = v.slug;",
        "",
        "-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).",
        "insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,",
        "  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)",
        "select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values"]
out.append(",\n".join(f"  ({q(r[0])}, {r[1]}, {q(r[2])}, {', '.join(num(x) for x in r[3:])})" for r in CIQUAL))
allnut = [r[0] for r in NUTRITION] + [r[0] for r in CIQUAL]
out += [") as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)",
        "join public.ingredients i on i.slug = v.slug;",
        "",
        "do $$",
        "begin",
        "  if (select count(*) from public.ingredient_nutrition n join public.ingredients i on i.id = n.ingredient_id",
        f"      where n.kcal is not null and i.slug in ({', '.join(q(s) for s in allnut)})) <> {len(allnut)} then",
        "    raise exception 'Valeur nutritionnelle manquante.';",
        "  end if;",
        "end;",
        "$$;",
        ""]
print("\n".join(out))
