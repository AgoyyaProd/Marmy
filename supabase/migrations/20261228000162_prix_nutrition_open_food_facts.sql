-- 0162 — Catégories Open Prices et valeurs nutritionnelles des ingrédients qui n'en avaient pas.
-- Fichier GÉNÉRÉ par scripts/generate-prix-nutrition-0162.py. Ne jamais éditer une fois appliqué.
-- 98 ingrédients reliés à une catégorie Open Prices vérifiée ; 10 reçoivent des valeurs nutritionnelles.
-- Catégories : taxonomie Open Food Facts (https://world.openfoodfacts.org), licence ODbL.

update public.ingredient_price_sources s set kind = v.kind, tags = v.tags, approximate = v.approximate
from (values
  ('jus-citron', 'product', array['en:lemon-juice']::text[], false),
  ('jus-citron-vert', 'product', array['en:lime-juices']::text[], false),
  ('poulet-haut-cuisse', 'product', array['en:chicken-thighs']::text[], true),
  ('levure-boulangere', 'product', array['en:baker-s-yeast']::text[], true),
  ('nuoc-mam', 'product', array['en:nuoc-mam-sauce']::text[], false),
  ('porc-poitrine', 'product', array['en:pork-belly']::text[], true),
  ('banane-plantain', 'raw', array['en:plantain-bananas']::text[], false),
  ('fromage-frais', 'product', array['en:cream-cheeses']::text[], false),
  ('fromage-frais-ail-fines-herbes', 'product', array['en:cream-cheeses']::text[], true),
  ('pousse-soja', 'product', array['en:sprouted-mung-beans']::text[], true),
  ('haricot-noir', 'product', array['en:black-beans']::text[], true),
  ('nouilles-oeufs', 'product', array['en:egg-noodles']::text[], true),
  ('saucisse-fumee', 'product', array['en:smoked-sausages']::text[], false),
  ('sauce-huitre', 'product', array['en:oyster-sauces']::text[], false),
  ('carotte-rapee', 'product', array['en:grated-carrots']::text[], false),
  ('beurre-cacahuete', 'product', array['en:peanut-butters']::text[], false),
  ('miso', 'product', array['en:misos']::text[], false),
  ('lait-concentre-sucre', 'product', array['en:evaporated-milks-with-sugar']::text[], false),
  ('tomate-sechee', 'product', array['en:dried-tomatoes-in-oil']::text[], false),
  ('kimchi', 'product', array['en:kimchi']::text[], false),
  ('riz-cuit-sachet', 'product', array['en:precooked-rices']::text[], false),
  ('epinard-galets', 'product', array['en:frozen-spinachs']::text[], false),
  ('farine-mais', 'product', array['en:cornmeal']::text[], false),
  ('nori', 'product', array['en:nori-seaweeds']::text[], false),
  ('roquette', 'product', array['en:rocket']::text[], false),
  ('legumes-ratatouille', 'product', array['en:frozen-mixed-vegetables']::text[], true),
  ('puree-flocons', 'product', array['en:instant-mashed-potatoes']::text[], false),
  ('haricot-vert-surgele', 'product', array['en:frozen-green-beans']::text[], false),
  ('melange-legumes', 'product', array['en:frozen-mixed-vegetables']::text[], false),
  ('legumes-wok', 'product', array['en:frozen-mixed-vegetables']::text[], true),
  ('legumes-couscous', 'product', array['en:frozen-mixed-vegetables']::text[], true),
  ('coquillettes', 'product', array['fr:coquillettes']::text[], false),
  ('clou-girofle', 'product', array['en:cloves']::text[], false),
  ('poudre-amande', 'product', array['en:ground-almonds']::text[], false),
  ('datte', 'product', array['en:dates']::text[], false),
  ('houmous', 'product', array['en:hummus']::text[], false),
  ('sauce-teriyaki', 'product', array['en:teriyaki-sauces']::text[], false),
  ('maquereau-boite', 'product', array['en:plain-mackerel-fillets']::text[], false),
  ('roquefort', 'product', array['en:roquefort-cheeses']::text[], false),
  ('tahin', 'product', array['en:tahini']::text[], false),
  ('porc-roti', 'product', array['en:pork-roasts']::text[], false),
  ('agneau-gigot', 'product', array['en:lamb-leg']::text[], false),
  ('falafel', 'product', array['en:falafels']::text[], false),
  ('origan', 'product', array['en:oregano']::text[], false),
  ('palet-legumes', 'product', array['en:vegetable-patties']::text[], false),
  ('graine-chia', 'product', array['en:chia']::text[], false),
  ('pdt-vapeur', 'product', array['en:steamed-potatoes']::text[], false),
  ('pates-fraiches', 'product', array['en:fresh-egg-pasta']::text[], false),
  ('raviolis-frais', 'product', array['en:fresh-ravioli']::text[], false),
  ('lentille-boite', 'product', array['en:canned-lentils']::text[], false),
  ('farine-pois-chiche', 'product', array['en:chickpea-flours']::text[], false),
  ('munster', 'product', array['en:munster']::text[], false),
  ('raclette', 'product', array['en:raclette']::text[], false),
  ('gruyere', 'product', array['en:gruyere-cheeses']::text[], false),
  ('mascarpone', 'product', array['en:mascarpone']::text[], false),
  ('blanc-dinde', 'product', array['en:turkey-breasts']::text[], false),
  ('feuille-riz', 'product', array['en:rice-paper']::text[], false),
  ('confiture-lait', 'product', array['en:milk-jams']::text[], false),
  ('feve', 'product', array['en:broad-beans']::text[], true),
  ('pignon', 'product', array['en:pine-nuts']::text[], false),
  ('gelatine', 'product', array['en:gelatin']::text[], false),
  ('pain-epices', 'product', array['en:gingerbreads']::text[], false),
  ('boudin-noir', 'product', array['en:sauteed-black-pudding']::text[], false),
  ('maquereau-fume', 'product', array['en:smoked-mackerels']::text[], false),
  ('niebe', 'product', array['en:black-eyed-peas']::text[], true),
  ('mil', 'product', array['en:millet']::text[], false),
  ('poulet-pilon', 'product', array['en:chicken-drumsticks']::text[], true),
  ('canard-magret', 'product', array['en:duck-breasts']::text[], false),
  ('boeuf-bavette', 'product', array['en:beef-flank-steak']::text[], false),
  ('reblochon', 'product', array['en:reblochon']::text[], false),
  ('maroilles', 'product', array['en:maroilles']::text[], false),
  ('biscuit-cuillere', 'product', array['en:sponge-fingers-biscuit']::text[], false),
  ('sarrasin', 'product', array['en:buckwheat']::text[], false),
  ('brie', 'product', array['en:bries']::text[], false),
  ('muffin-anglais', 'product', array['en:english-muffins']::text[], false),
  ('glace-vanille', 'product', array['en:vanilla-ice-cream-tubs']::text[], true),
  ('camembert', 'product', array['en:camemberts']::text[], false),
  ('gouda', 'product', array['en:gouda']::text[], false),
  ('farine-chataigne', 'product', array['en:chestnut-flours']::text[], false),
  ('pecorino', 'product', array['en:pecorino']::text[], false),
  ('farine-riz', 'product', array['en:rice-flours']::text[], false),
  ('farine-sarrasin', 'product', array['en:buckwheat-flours']::text[], false),
  ('saint-nectaire', 'product', array['en:saint-nectaire']::text[], false),
  ('burrata', 'product', array['en:burrata']::text[], false),
  ('cantal', 'product', array['en:cantal']::text[], false),
  ('beaufort', 'product', array['en:beaufort']::text[], false),
  ('gorgonzola', 'product', array['en:gorgonzolas']::text[], false),
  ('fourme-ambert', 'product', array['en:fourme-d-ambert-cheese-from-cow-s-milk']::text[], false),
  ('noix-cajou', 'product', array['en:cashew-nuts']::text[], false),
  ('cardamome', 'product', array['en:cardamom']::text[], false),
  ('mont-d-or', 'product', array['en:mont-d-or']::text[], false),
  ('morbier', 'product', array['en:morbier']::text[], false),
  ('fecule-pdt', 'product', array['en:potato-starches']::text[], false),
  ('carvi', 'product', array['en:caraway-seeds']::text[], false),
  ('pain-seigle', 'product', array['en:rye-breads']::text[], false),
  ('haddock', 'product', array['en:haddock']::text[], false),
  ('babeurre', 'product', array['en:buttermilks']::text[], false),
  ('sauce-piquante', 'product', array['en:hot-sauces']::text[], true)
) as v(slug, kind, tags, approximate)
join public.ingredients i on i.slug = v.slug
where s.ingredient_id = i.id and s.kind = 'none';

do $$
begin
  if (select count(*) from public.ingredient_price_sources s join public.ingredients i on i.id = s.ingredient_id
      where s.kind <> 'none' and i.slug in ('jus-citron', 'jus-citron-vert', 'poulet-haut-cuisse', 'levure-boulangere', 'nuoc-mam', 'porc-poitrine', 'banane-plantain', 'fromage-frais', 'fromage-frais-ail-fines-herbes', 'pousse-soja', 'haricot-noir', 'nouilles-oeufs', 'saucisse-fumee', 'sauce-huitre', 'carotte-rapee', 'beurre-cacahuete', 'miso', 'lait-concentre-sucre', 'tomate-sechee', 'kimchi', 'riz-cuit-sachet', 'epinard-galets', 'farine-mais', 'nori', 'roquette', 'legumes-ratatouille', 'puree-flocons', 'haricot-vert-surgele', 'melange-legumes', 'legumes-wok', 'legumes-couscous', 'coquillettes', 'clou-girofle', 'poudre-amande', 'datte', 'houmous', 'sauce-teriyaki', 'maquereau-boite', 'roquefort', 'tahin', 'porc-roti', 'agneau-gigot', 'falafel', 'origan', 'palet-legumes', 'graine-chia', 'pdt-vapeur', 'pates-fraiches', 'raviolis-frais', 'lentille-boite', 'farine-pois-chiche', 'munster', 'raclette', 'gruyere', 'mascarpone', 'blanc-dinde', 'feuille-riz', 'confiture-lait', 'feve', 'pignon', 'gelatine', 'pain-epices', 'boudin-noir', 'maquereau-fume', 'niebe', 'mil', 'poulet-pilon', 'canard-magret', 'boeuf-bavette', 'reblochon', 'maroilles', 'biscuit-cuillere', 'sarrasin', 'brie', 'muffin-anglais', 'glace-vanille', 'camembert', 'gouda', 'farine-chataigne', 'pecorino', 'farine-riz', 'farine-sarrasin', 'saint-nectaire', 'burrata', 'cantal', 'beaufort', 'gorgonzola', 'fourme-ambert', 'noix-cajou', 'cardamome', 'mont-d-or', 'morbier', 'fecule-pdt', 'carvi', 'pain-seigle', 'haddock', 'babeurre', 'sauce-piquante')) <> 98 then
    raise exception 'Correspondance de prix manquante.';
  end if;
end;
$$;

-- Ricotta et câpres : la fiche Ciqual n'avait pas d'énergie ; remplacée par la médiane Open Food Facts.
update public.ingredient_nutrition n set ciqual_code = null, ciqual_name = null, kcal = v.kcal,
  proteins_g = v.p, carbs_g = v.c, sugars_g = v.s, fat_g = v.f, saturated_fat_g = v.sf, fiber_g = v.fi,
  salt_g = v.salt, source = 'Open Food Facts', note = v.note
from (values
  ('capre', 29.0, 2.0, 2.1, 0.1, 0.5, 0.1, 3.1, 5.65, 'Médiane de 65 câpres en saumure ou au vinaigre, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; Ciqual sans énergie.'),
  ('ricotta', 148.0, 8.0, 3.5, 3.0, 11.0, 7.6, 0.0, 0.38, 'Médiane de 93 ricottas, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; Ciqual sans énergie.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug
where n.ingredient_id = i.id and n.kcal is null;

-- Absents de Ciqual : médiane des produits d'une catégorie Open Food Facts, pour 100 g.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('ciboulette', 31.0, 2.8, 1.8, 1.6, 0.6, 0.1, 3.5, 0.02, 'Médiane de 21 ciboulettes fraîches ou surgelées, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 12.'),
  ('tomate-sechee', 194.0, 3.5, 10.0, 7.5, 13.33, 1.5, 5.9, 2.42, 'Médiane de 95 tomates séchées à l''huile, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 67.'),
  ('pate-curry', 146.0, 2.8, 12.2, 4.65, 9.35, 1.6, 4.11, 4.8, 'Médiane de 98 pâtes de curry, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 64.'),
  ('feuille-riz', 341.0, 1.0, 82.1, 0.45, 0.23, 0.1, 0.1, 0.96, 'Médiane de 93 galettes de riz à rouleaux, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 38.'),
  ('anis-etoile', 355.0, 17.6, 50.0, 0.0, 15.9, 0.59, 15.0, 0.04, 'Médiane de 9 badianes, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sucres sur 7, saturés sur 6, fibres sur 4.'),
  ('doenjang', 150.0, 14.0, 17.6, 5.5, 2.5, 0.0, null, 11.0, 'Médiane de 9 pâtes doenjang, Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres trop peu renseignées.'),
  ('mousseron', 293.0, 21.0, 28.0, 2.2, 2.3, 0.4, 22.2, 0.04, 'Médiane de 92 champignons séchés (surtout cèpes), Open Food Facts (ODbL), relevée le 28 décembre 2026 ; approchant.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('piment-poblano', 20151, 'Piment, cru', 37.4, 1.87, 5.75, 4.01, 0.44, 0.042, 1.5, 0.023)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

do $$
begin
  if (select count(*) from public.ingredient_nutrition n join public.ingredients i on i.id = n.ingredient_id
      where n.kcal is not null and i.slug in ('ciboulette', 'capre', 'ricotta', 'tomate-sechee', 'pate-curry', 'feuille-riz', 'anis-etoile', 'doenjang', 'mousseron', 'piment-poblano')) <> 10 then
    raise exception 'Valeur nutritionnelle manquante.';
  end if;
end;
$$;

