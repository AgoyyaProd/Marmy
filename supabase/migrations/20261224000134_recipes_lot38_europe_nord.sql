-- 0134 — Trente-huitième lot de recettes du catalogue (publiées et validées) :
-- Europe centrale, de l'Est et du Nord, de 24 à 54 g de protéines par part (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot38.py depuis scripts/data/recipes-lot38.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 12 recettes, 135 lignes d'ingrédients, 61 étapes.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('saucisse-fumee', 'Saucisse fumée', 'viandes', 'count', null, 140)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('saucisse fumee', 'saucisse-fumee'),
  ('saucisses fumees', 'saucisse-fumee'),
  ('saucisse de montbeliard', 'saucisse-fumee'),
  ('saucisse de morteau', 'saucisse-fumee'),
  ('rookworst', 'saucisse-fumee'),
  ('kielbasa', 'saucisse-fumee'),
  ('saucisse polonaise', 'saucisse-fumee')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)
select i.id, v.diet from (values
  ('saucisse-fumee', 'vegetarian'),
  ('saucisse-fumee', 'vegan'),
  ('saucisse-fumee', 'pescetarian'),
  ('saucisse-fumee', 'no_pork')
) as v(slug, diet) join public.ingredients i on i.slug = v.slug;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('saucisse-fumee')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('saucisse-fumee', 30102, 'Saucisse fumée à cuire', 336.0, 15.6, null::numeric, 0.0, 30.4, null::numeric, 0.0, 2.04)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('schnitzel-veau-salade-pommes-de-terre', 'Schnitzel de veau pané, salade de pommes de terre tiède', 'L''escalope viennoise : du veau aplati, pané à la farine, à l''œuf et à la chapelure, et doré au beurre jusqu''à ce que la panure gonfle. Avec une salade de pommes de terre tiède au bouillon, au vinaigre et à la ciboulette.', 'Les escalopes sont meilleures tout juste cuites ; la salade se garde 2 jours au réfrigérateur.', 4, 30, 25, array['plat', 'poele', 'monde']::text[]),
  ('rouladen-boeuf-moutarde-cornichons', 'Rouladen, paupiettes de bœuf à la moutarde et aux cornichons', 'Le plat du dimanche allemand : de fines tranches de bœuf tartinées de moutarde, roulées autour de lardons, d''oignon et de cornichons, puis braisées au vin rouge. Servies avec des pommes de terre.', 'Se garde 3 jours au réfrigérateur et 3 mois au congélateur dans leur sauce.', 4, 30, 90, array['plat', 'mijote', 'monde']::text[]),
  ('kasespatzle-oignons-frits', 'Käsespätzle, spaetzle au fromage et aux oignons frits', 'Le gratin des Alpes allemandes et autrichiennes : des spaetzle en couches avec de l''emmental fondu, couverts d''oignons frits au beurre et de ciboulette. Avec une salade verte.', 'Se garde 2 jours au réfrigérateur ; réchauffer au four.', 4, 15, 30, array['plat', 'poele', 'four', 'monde']::text[]),
  ('konigsberger-klopse-sauce-capres', 'Königsberger Klopse, boulettes pochées sauce aux câpres', 'Les boulettes de Königsberg : du bœuf et du porc hachés pochés dans un bouillon, puis nappés d''une sauce blanche au citron et aux câpres. Servies avec des pommes de terre à l''eau.', 'Se garde 3 jours au réfrigérateur ; les boulettes pochées se congèlent 3 mois.', 4, 30, 30, array['plat', 'mijote', 'monde']::text[]),
  ('golabki-chou-farci-tomate', 'Gołąbki, feuilles de chou farcies sauce tomate', 'Les choux farcis polonais : de grandes feuilles de chou blanchies, roulées autour d''une farce de bœuf haché, de riz et d''oignon, et cuites au four dans une sauce tomate, avec un peu de crème et d''aneth.', 'Se garde 3 jours au réfrigérateur et 3 mois au congélateur ; meilleur réchauffé.', 4, 40, 60, array['plat', 'four', 'monde', 'batch-cooking']::text[]),
  ('bigos-chou-frais-saucisse-porc', 'Bigos au chou frais, porc et saucisse fumée', 'La version au chou frais du ragoût polonais du chasseur : du chou mijoté longuement avec de l''épaule de porc, de la saucisse fumée, des lardons, des champignons et du vin rouge, avec du paprika et du laurier.', 'Se garde 5 jours au réfrigérateur et 3 mois au congélateur ; meilleur réchauffé plusieurs fois.', 4, 25, 100, array['plat', 'mijote', 'monde', 'batch-cooking']::text[]),
  ('lohikeitto-soupe-saumon-aneth', 'Lohikeitto, soupe finlandaise au saumon et à l''aneth', 'La soupe de saumon finlandaise : des pommes de terre, du poireau et des carottes cuits dans un bouillon, puis du saumon en cubes poché quelques minutes, un peu de crème et beaucoup d''aneth.', 'Se garde 2 jours au réfrigérateur ; réchauffer doucement.', 4, 20, 30, array['soupe', 'mijote', 'monde']::text[]),
  ('farikal-agneau-chou-poivre', 'Fårikål, agneau et chou au poivre', 'Le plat national norvégien : de l''agneau et du chou en couches, cuits très longuement avec seulement des grains de poivre, du sel et un peu d''eau, jusqu''à ce que la viande se défasse. Servi avec des pommes de terre.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 20, 120, array['plat', 'mijote', 'monde', 'economique']::text[]),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'Pytt i panna, poêlée suédoise, œuf au plat et betterave', 'Le plat suédois des restes : des pommes de terre, de l''oignon et de la saucisse fumée en petits dés, rissolés à la poêle, servis avec un œuf au plat et de la betterave au vinaigre.', 'La poêlée se garde 2 jours au réfrigérateur ; les œufs, au moment.', 4, 20, 30, array['plat', 'poele', 'monde', 'anti-gaspi', 'economique']::text[]),
  ('stamppot-chou-saucisse-fumee', 'Stamppot au chou et à la saucisse fumée', 'La purée néerlandaise de l''hiver : des pommes de terre écrasées avec du chou émincé, du lait et du beurre, servies avec une saucisse fumée chaude et de la moutarde.', 'Se garde 3 jours au réfrigérateur ; réchauffer à la poêle.', 4, 20, 30, array['plat', 'mijote', 'monde', 'economique']::text[]),
  ('boeuf-stroganoff-champignons-riz', 'Bœuf Stroganoff aux champignons, riz', 'Le classique russe : des lanières de bœuf saisies, puis une sauce aux champignons et aux oignons liée à la crème, relevée de moutarde et de paprika. Servi avec du riz.', 'Se garde 2 jours au réfrigérateur ; réchauffer sans faire bouillir.', 4, 20, 25, array['plat', 'poele', 'monde']::text[]),
  ('bortsch-boeuf-betterave', 'Bortsch au bœuf et à la betterave', 'La soupe rouge d''Ukraine : un bouillon de bœuf avec de la betterave, du chou, des pommes de terre, des carottes et de l''oignon, acidulé au vinaigre et servi avec de la crème et de l''aneth.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 30, 120, array['soupe', 'mijote', 'monde', 'batch-cooking']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('schnitzel-veau-salade-pommes-de-terre', 'veau-escalope', 600, 'g', false, '4 escalopes', 0),
  ('schnitzel-veau-salade-pommes-de-terre', 'farine', 50, 'g', false, null, 1),
  ('schnitzel-veau-salade-pommes-de-terre', 'oeuf', 2, 'piece', false, null, 2),
  ('schnitzel-veau-salade-pommes-de-terre', 'chapelure', 100, 'g', false, null, 3),
  ('schnitzel-veau-salade-pommes-de-terre', 'beurre', 40, 'g', false, null, 4),
  ('schnitzel-veau-salade-pommes-de-terre', 'huile-tournesol', 4, 'tbsp', false, null, 5),
  ('schnitzel-veau-salade-pommes-de-terre', 'pomme-de-terre', 800, 'g', false, 'à chair ferme', 6),
  ('schnitzel-veau-salade-pommes-de-terre', 'bouillon-boeuf', 1, 'piece', false, null, 7),
  ('schnitzel-veau-salade-pommes-de-terre', 'eau', 150, 'ml', false, null, 8),
  ('schnitzel-veau-salade-pommes-de-terre', 'vinaigre', 3, 'tbsp', false, null, 9),
  ('schnitzel-veau-salade-pommes-de-terre', 'moutarde', 10, 'g', false, null, 10),
  ('schnitzel-veau-salade-pommes-de-terre', 'oignon', 1, 'piece', false, null, 11),
  ('schnitzel-veau-salade-pommes-de-terre', 'ciboulette', 15, 'g', false, null, 12),
  ('schnitzel-veau-salade-pommes-de-terre', 'citron', 1, 'piece', false, 'en quartiers', 13),
  ('rouladen-boeuf-moutarde-cornichons', 'boeuf-rumsteck', 700, 'g', false, 'en 4 tranches très fines', 0),
  ('rouladen-boeuf-moutarde-cornichons', 'moutarde', 30, 'g', false, null, 1),
  ('rouladen-boeuf-moutarde-cornichons', 'lardon', 100, 'g', false, null, 2),
  ('rouladen-boeuf-moutarde-cornichons', 'oignon', 2, 'piece', false, null, 3),
  ('rouladen-boeuf-moutarde-cornichons', 'cornichon', 60, 'g', false, null, 4),
  ('rouladen-boeuf-moutarde-cornichons', 'vin-rouge', 200, 'ml', false, null, 5),
  ('rouladen-boeuf-moutarde-cornichons', 'bouillon-boeuf', 1, 'piece', false, null, 6),
  ('rouladen-boeuf-moutarde-cornichons', 'eau', 300, 'ml', false, null, 7),
  ('rouladen-boeuf-moutarde-cornichons', 'carotte', 1, 'piece', false, null, 8),
  ('rouladen-boeuf-moutarde-cornichons', 'farine', 1, 'tbsp', false, null, 9),
  ('rouladen-boeuf-moutarde-cornichons', 'huile-tournesol', 2, 'tbsp', false, null, 10),
  ('rouladen-boeuf-moutarde-cornichons', 'pomme-de-terre', 800, 'g', false, null, 11),
  ('kasespatzle-oignons-frits', 'spaetzle', 600, 'g', false, null, 0),
  ('kasespatzle-oignons-frits', 'emmental', 200, 'g', false, 'râpé', 1),
  ('kasespatzle-oignons-frits', 'oignon', 3, 'piece', false, null, 2),
  ('kasespatzle-oignons-frits', 'beurre', 30, 'g', false, null, 3),
  ('kasespatzle-oignons-frits', 'ciboulette', 15, 'g', false, null, 4),
  ('kasespatzle-oignons-frits', 'salade', 1, 'piece', false, null, 5),
  ('kasespatzle-oignons-frits', 'vinaigre', 1, 'tbsp', false, null, 6),
  ('kasespatzle-oignons-frits', 'huile-tournesol', 2, 'tbsp', false, null, 7),
  ('kasespatzle-oignons-frits', 'poivre', null, null, true, null, 8),
  ('konigsberger-klopse-sauce-capres', 'boeuf-hache', 300, 'g', false, null, 0),
  ('konigsberger-klopse-sauce-capres', 'porc', 200, 'g', false, 'haché', 1),
  ('konigsberger-klopse-sauce-capres', 'pain', 60, 'g', false, 'rassis', 2),
  ('konigsberger-klopse-sauce-capres', 'oeuf', 1, 'piece', false, null, 3),
  ('konigsberger-klopse-sauce-capres', 'oignon', 1, 'piece', false, null, 4),
  ('konigsberger-klopse-sauce-capres', 'bouillon-boeuf', 2, 'piece', false, null, 5),
  ('konigsberger-klopse-sauce-capres', 'eau', 1000, 'ml', false, null, 6),
  ('konigsberger-klopse-sauce-capres', 'beurre', 30, 'g', false, null, 7),
  ('konigsberger-klopse-sauce-capres', 'farine', 30, 'g', false, null, 8),
  ('konigsberger-klopse-sauce-capres', 'creme', 100, 'ml', false, null, 9),
  ('konigsberger-klopse-sauce-capres', 'capre', 30, 'g', false, null, 10),
  ('konigsberger-klopse-sauce-capres', 'jus-citron', 1, 'tbsp', false, null, 11),
  ('konigsberger-klopse-sauce-capres', 'pomme-de-terre', 800, 'g', false, null, 12),
  ('konigsberger-klopse-sauce-capres', 'persil', 10, 'g', false, null, 13),
  ('golabki-chou-farci-tomate', 'chou-vert', 800, 'g', false, 'un chou entier', 0),
  ('golabki-chou-farci-tomate', 'boeuf-hache', 500, 'g', false, null, 1),
  ('golabki-chou-farci-tomate', 'riz', 120, 'g', false, null, 2),
  ('golabki-chou-farci-tomate', 'oignon', 2, 'piece', false, null, 3),
  ('golabki-chou-farci-tomate', 'ail', 2, 'piece', false, null, 4),
  ('golabki-chou-farci-tomate', 'tomate-concassee', 400, 'g', false, null, 5),
  ('golabki-chou-farci-tomate', 'concentre-tomate', 20, 'g', false, null, 6),
  ('golabki-chou-farci-tomate', 'bouillon-boeuf', 1, 'piece', false, null, 7),
  ('golabki-chou-farci-tomate', 'eau', 300, 'ml', false, null, 8),
  ('golabki-chou-farci-tomate', 'creme', 100, 'ml', false, null, 9),
  ('golabki-chou-farci-tomate', 'aneth', 10, 'g', false, null, 10),
  ('golabki-chou-farci-tomate', 'huile-tournesol', 1, 'tbsp', false, null, 11),
  ('bigos-chou-frais-saucisse-porc', 'chou-vert', 800, 'g', false, null, 0),
  ('bigos-chou-frais-saucisse-porc', 'porc-epaule', 400, 'g', false, 'en cubes', 1),
  ('bigos-chou-frais-saucisse-porc', 'saucisse-fumee', 2, 'piece', false, null, 2),
  ('bigos-chou-frais-saucisse-porc', 'lardon', 100, 'g', false, null, 3),
  ('bigos-chou-frais-saucisse-porc', 'champignon', 150, 'g', false, null, 4),
  ('bigos-chou-frais-saucisse-porc', 'oignon', 2, 'piece', false, null, 5),
  ('bigos-chou-frais-saucisse-porc', 'concentre-tomate', 30, 'g', false, null, 6),
  ('bigos-chou-frais-saucisse-porc', 'vin-rouge', 150, 'ml', false, null, 7),
  ('bigos-chou-frais-saucisse-porc', 'paprika', 3, 'g', false, null, 8),
  ('bigos-chou-frais-saucisse-porc', 'laurier', 2, 'piece', false, null, 9),
  ('bigos-chou-frais-saucisse-porc', 'eau', 300, 'ml', false, null, 10),
  ('bigos-chou-frais-saucisse-porc', 'pomme-de-terre', 600, 'g', false, null, 11),
  ('lohikeitto-soupe-saumon-aneth', 'saumon', 500, 'g', false, 'sans peau, en cubes', 0),
  ('lohikeitto-soupe-saumon-aneth', 'pomme-de-terre', 600, 'g', false, null, 1),
  ('lohikeitto-soupe-saumon-aneth', 'poireau', 1, 'piece', false, null, 2),
  ('lohikeitto-soupe-saumon-aneth', 'carotte', 2, 'piece', false, null, 3),
  ('lohikeitto-soupe-saumon-aneth', 'beurre', 20, 'g', false, null, 4),
  ('lohikeitto-soupe-saumon-aneth', 'bouillon-legumes', 1, 'piece', false, null, 5),
  ('lohikeitto-soupe-saumon-aneth', 'eau', 1000, 'ml', false, null, 6),
  ('lohikeitto-soupe-saumon-aneth', 'creme', 200, 'ml', false, null, 7),
  ('lohikeitto-soupe-saumon-aneth', 'aneth', 15, 'g', false, null, 8),
  ('lohikeitto-soupe-saumon-aneth', 'poivre', null, null, true, null, 9),
  ('farikal-agneau-chou-poivre', 'agneau-collier', 1000, 'g', false, 'en morceaux', 0),
  ('farikal-agneau-chou-poivre', 'chou-vert', 1000, 'g', false, 'en quartiers', 1),
  ('farikal-agneau-chou-poivre', 'poivre', 10, 'g', false, 'en grains', 2),
  ('farikal-agneau-chou-poivre', 'farine', 2, 'tbsp', false, null, 3),
  ('farikal-agneau-chou-poivre', 'eau', 500, 'ml', false, null, 4),
  ('farikal-agneau-chou-poivre', 'sel', 10, 'g', false, null, 5),
  ('farikal-agneau-chou-poivre', 'pomme-de-terre', 800, 'g', false, null, 6),
  ('farikal-agneau-chou-poivre', 'persil', 10, 'g', false, null, 7),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'pomme-de-terre', 800, 'g', false, null, 0),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'saucisse-fumee', 2, 'piece', false, null, 1),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'oignon', 2, 'piece', false, null, 2),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'beurre', 20, 'g', false, null, 3),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'huile-tournesol', 2, 'tbsp', false, null, 4),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'oeuf', 4, 'piece', false, null, 5),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'betterave', 300, 'g', false, 'cuite', 6),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'vinaigre', 2, 'tbsp', false, null, 7),
  ('pytt-i-panna-saucisse-oeuf-betterave', 'ciboulette', 10, 'g', false, null, 8),
  ('stamppot-chou-saucisse-fumee', 'pomme-de-terre', 1200, 'g', false, null, 0),
  ('stamppot-chou-saucisse-fumee', 'chou-vert', 600, 'g', false, 'émincé finement', 1),
  ('stamppot-chou-saucisse-fumee', 'saucisse-fumee', 4, 'piece', false, null, 2),
  ('stamppot-chou-saucisse-fumee', 'lait', 150, 'ml', false, null, 3),
  ('stamppot-chou-saucisse-fumee', 'beurre', 30, 'g', false, null, 4),
  ('stamppot-chou-saucisse-fumee', 'lardon', 80, 'g', true, null, 5),
  ('stamppot-chou-saucisse-fumee', 'moutarde', 20, 'g', false, null, 6),
  ('stamppot-chou-saucisse-fumee', 'muscade', null, null, true, null, 7),
  ('stamppot-chou-saucisse-fumee', 'poivre', null, null, true, null, 8),
  ('boeuf-stroganoff-champignons-riz', 'boeuf-rumsteck', 600, 'g', false, 'en lanières', 0),
  ('boeuf-stroganoff-champignons-riz', 'champignon', 300, 'g', false, null, 1),
  ('boeuf-stroganoff-champignons-riz', 'oignon', 2, 'piece', false, null, 2),
  ('boeuf-stroganoff-champignons-riz', 'beurre', 30, 'g', false, null, 3),
  ('boeuf-stroganoff-champignons-riz', 'paprika', 3, 'g', false, null, 4),
  ('boeuf-stroganoff-champignons-riz', 'moutarde', 15, 'g', false, null, 5),
  ('boeuf-stroganoff-champignons-riz', 'bouillon-boeuf', 1, 'piece', false, null, 6),
  ('boeuf-stroganoff-champignons-riz', 'eau', 150, 'ml', false, null, 7),
  ('boeuf-stroganoff-champignons-riz', 'creme', 200, 'ml', false, null, 8),
  ('boeuf-stroganoff-champignons-riz', 'cornichon', 40, 'g', true, null, 9),
  ('boeuf-stroganoff-champignons-riz', 'persil', 10, 'g', false, null, 10),
  ('boeuf-stroganoff-champignons-riz', 'riz', 300, 'g', false, null, 11),
  ('bortsch-boeuf-betterave', 'boeuf-paleron', 500, 'g', false, null, 0),
  ('bortsch-boeuf-betterave', 'betterave', 600, 'g', false, 'crue', 1),
  ('bortsch-boeuf-betterave', 'chou-vert', 300, 'g', false, null, 2),
  ('bortsch-boeuf-betterave', 'pomme-de-terre', 300, 'g', false, null, 3),
  ('bortsch-boeuf-betterave', 'carotte', 1, 'piece', false, null, 4),
  ('bortsch-boeuf-betterave', 'oignon', 1, 'piece', false, null, 5),
  ('bortsch-boeuf-betterave', 'ail', 2, 'piece', false, null, 6),
  ('bortsch-boeuf-betterave', 'concentre-tomate', 30, 'g', false, null, 7),
  ('bortsch-boeuf-betterave', 'vinaigre', 2, 'tbsp', false, null, 8),
  ('bortsch-boeuf-betterave', 'laurier', 2, 'piece', false, null, 9),
  ('bortsch-boeuf-betterave', 'eau', 2000, 'ml', false, null, 10),
  ('bortsch-boeuf-betterave', 'huile-tournesol', 1, 'tbsp', false, null, 11),
  ('bortsch-boeuf-betterave', 'creme', 100, 'ml', false, null, 12),
  ('bortsch-boeuf-betterave', 'aneth', 10, 'g', false, null, 13)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('schnitzel-veau-salade-pommes-de-terre', 1, 'Cuire les pommes de terre dans l''eau salée, 20 minutes, jusqu''à ce qu''elles soient tendres ; les peler et les trancher encore chaudes.'),
  ('schnitzel-veau-salade-pommes-de-terre', 2, 'Chauffer l''eau avec le bouillon émietté, le vinaigre, la moutarde et l''oignon haché finement, verser sur les pommes de terre avec 2 cuillerées d''huile et laisser absorber 15 minutes, puis ajouter la ciboulette.'),
  ('schnitzel-veau-salade-pommes-de-terre', 3, 'Aplatir les escalopes au rouleau sur 5 mm, les saler, puis les passer dans la farine, l''œuf battu et la chapelure, sans trop appuyer.'),
  ('schnitzel-veau-salade-pommes-de-terre', 4, 'Chauffer le beurre et le reste d''huile dans une grande poêle et dorer les escalopes 2 à 3 minutes de chaque côté, en secouant la poêle pour que la panure gonfle.'),
  ('schnitzel-veau-salade-pommes-de-terre', 5, 'Égoutter sur du papier absorbant et servir avec la salade et les quartiers de citron.'),
  ('rouladen-boeuf-moutarde-cornichons', 1, 'Tartiner chaque tranche de bœuf de moutarde, poser des lardons, un peu d''oignon émincé et des cornichons en lanières, rouler serré et fermer avec une pique ou de la ficelle.'),
  ('rouladen-boeuf-moutarde-cornichons', 2, 'Dorer les rouleaux dans l''huile, 8 minutes dans une cocotte, puis les réserver.'),
  ('rouladen-boeuf-moutarde-cornichons', 3, 'Faire revenir le reste d''oignon et la carotte en dés 5 minutes, saupoudrer de farine, puis verser le vin, l''eau et le bouillon émietté.'),
  ('rouladen-boeuf-moutarde-cornichons', 4, 'Remettre les rouleaux, couvrir et mijoter 1 heure 30 à feu doux, jusqu''à ce qu''ils soient tendres.'),
  ('rouladen-boeuf-moutarde-cornichons', 5, 'Pendant la dernière demi-heure, cuire les pommes de terre à l''eau ; servir les rouleaux nappés de sauce avec les pommes de terre.'),
  ('kasespatzle-oignons-frits', 1, 'Faire dorer les oignons en fines lamelles dans le beurre, 15 minutes à feu moyen, jusqu''à ce qu''ils soient bruns et croustillants.'),
  ('kasespatzle-oignons-frits', 2, 'Préchauffer le four à 200 °C et cuire les spaetzle selon le paquet ; les égoutter.'),
  ('kasespatzle-oignons-frits', 3, 'Alterner dans un plat chaud des couches de spaetzle et de fromage, en poivrant chaque couche.'),
  ('kasespatzle-oignons-frits', 4, 'Enfourner 8 minutes, jusqu''à ce que le fromage soit fondu, puis couvrir des oignons frits et de ciboulette.'),
  ('kasespatzle-oignons-frits', 5, 'Servir avec la salade assaisonnée de vinaigre et d''huile.'),
  ('konigsberger-klopse-sauce-capres', 1, 'Faire tremper le pain dans un peu d''eau, l''essorer et le mélanger aux viandes, à l''œuf, à l''oignon râpé, au sel et au poivre ; former des boulettes de la taille d''une balle de golf.'),
  ('konigsberger-klopse-sauce-capres', 2, 'Porter l''eau à frémissement avec le bouillon, y pocher les boulettes 12 minutes, puis les retirer et garder le bouillon.'),
  ('konigsberger-klopse-sauce-capres', 3, 'Cuire les pommes de terre à l''eau salée, 20 minutes.'),
  ('konigsberger-klopse-sauce-capres', 4, 'Faire fondre le beurre, ajouter la farine et cuire 1 minute, puis verser peu à peu une bonne moitié du bouillon en fouettant et cuire 5 minutes.'),
  ('konigsberger-klopse-sauce-capres', 5, 'Ajouter la crème, les câpres et le jus de citron, remettre les boulettes 3 minutes et servir avec les pommes de terre et le persil.'),
  ('golabki-chou-farci-tomate', 1, 'Cuire le riz 10 minutes à l''eau salée, il doit rester ferme, et l''égoutter.'),
  ('golabki-chou-farci-tomate', 2, 'Évider le trognon du chou et le plonger 5 minutes dans l''eau bouillante, puis détacher une douzaine de grandes feuilles et amincir leur côte au couteau.'),
  ('golabki-chou-farci-tomate', 3, 'Faire fondre les oignons hachés et l''ail dans l''huile, 6 minutes, et en mélanger la moitié avec le bœuf, le riz, du sel et du poivre.'),
  ('golabki-chou-farci-tomate', 4, 'Garnir chaque feuille de farce, rouler en serrant et rentrer les côtés, puis ranger les rouleaux dans un plat.'),
  ('golabki-chou-farci-tomate', 5, 'Mélanger les tomates, le concentre, le reste d''oignon, l''eau et le bouillon émietté, verser sur les rouleaux, couvrir et cuire 1 heure au four à 180 °C.'),
  ('golabki-chou-farci-tomate', 6, 'Servir nappé de crème et parsemé d''aneth.'),
  ('bigos-chou-frais-saucisse-porc', 1, 'Faire revenir les lardons dans une grande cocotte, puis dorer le porc salé 8 minutes dans leur graisse.'),
  ('bigos-chou-frais-saucisse-porc', 2, 'Ajouter les oignons émincés et les champignons, et cuire 5 minutes.'),
  ('bigos-chou-frais-saucisse-porc', 3, 'Ajouter le chou émincé, le concentre de tomate, le paprika, le laurier, le vin et l''eau, couvrir et mijoter 1 heure à feu doux.'),
  ('bigos-chou-frais-saucisse-porc', 4, 'Ajouter la saucisse en rondelles et cuire encore 30 minutes, jusqu''à ce que le chou soit fondant et presque sans jus.'),
  ('bigos-chou-frais-saucisse-porc', 5, 'Pendant ce temps, cuire les pommes de terre à l''eau et servir avec le bigos.'),
  ('lohikeitto-soupe-saumon-aneth', 1, 'Faire fondre le poireau émincé dans le beurre, 5 minutes dans une cocotte.'),
  ('lohikeitto-soupe-saumon-aneth', 2, 'Ajouter les pommes de terre en cubes, les carottes en rondelles, l''eau et le bouillon émietté, et cuire 15 minutes.'),
  ('lohikeitto-soupe-saumon-aneth', 3, 'Ajouter la crème et porter à frémissement.'),
  ('lohikeitto-soupe-saumon-aneth', 4, 'Ajouter le saumon et cuire 5 minutes à feu doux, sans faire bouillir, jusqu''à ce qu''il soit tout juste cuit.'),
  ('lohikeitto-soupe-saumon-aneth', 5, 'Saler, poivrer et servir parsemé d''aneth ciselé.'),
  ('farikal-agneau-chou-poivre', 1, 'Disposer dans une grande cocotte une couche d''agneau, puis une couche de chou, en saupoudrant chaque couche de farine, de sel et de grains de poivre.'),
  ('farikal-agneau-chou-poivre', 2, 'Recommencer jusqu''à épuisement, en finissant par du chou.'),
  ('farikal-agneau-chou-poivre', 3, 'Verser l''eau, porter à ébullition, couvrir et cuire 2 heures à feu doux, sans remuer, jusqu''à ce que l''agneau se détache de l''os.'),
  ('farikal-agneau-chou-poivre', 4, 'Pendant la dernière demi-heure, cuire les pommes de terre à l''eau salée.'),
  ('farikal-agneau-chou-poivre', 5, 'Servir l''agneau et le chou avec leur jus, les pommes de terre et le persil.'),
  ('pytt-i-panna-saucisse-oeuf-betterave', 1, 'Couper la betterave en dés et la mélanger avec le vinaigre et une pincée de sel et de sucre.'),
  ('pytt-i-panna-saucisse-oeuf-betterave', 2, 'Couper les pommes de terre, la saucisse et les oignons en petits dés de même taille.'),
  ('pytt-i-panna-saucisse-oeuf-betterave', 3, 'Rissoler les pommes de terre dans l''huile et le beurre, 15 minutes à feu moyen en remuant, jusqu''à ce qu''elles soient dorées.'),
  ('pytt-i-panna-saucisse-oeuf-betterave', 4, 'Ajouter les oignons et la saucisse, et cuire encore 10 minutes, jusqu''à ce que tout soit doré ; saler et poivrer.'),
  ('pytt-i-panna-saucisse-oeuf-betterave', 5, 'Cuire les œufs au plat et servir sur la poêlée, avec la betterave et la ciboulette.'),
  ('stamppot-chou-saucisse-fumee', 1, 'Mettre les pommes de terre en morceaux dans une grande casserole d''eau salée, poser le chou par-dessus et cuire 20 minutes, jusqu''à ce que tout soit tendre.'),
  ('stamppot-chou-saucisse-fumee', 2, 'Pendant ce temps, chauffer les saucisses 15 minutes dans l''eau frémissante, sans bouillir ; dorer les lardons à la poêle si on en met.'),
  ('stamppot-chou-saucisse-fumee', 3, 'Égoutter les pommes de terre et le chou, et les écraser au presse-purée avec le lait chaud et le beurre.'),
  ('stamppot-chou-saucisse-fumee', 4, 'Ajouter les lardons, saler, poivrer et râper un peu de muscade.'),
  ('stamppot-chou-saucisse-fumee', 5, 'Servir la purée avec les saucisses en tronçons et la moutarde.'),
  ('boeuf-stroganoff-champignons-riz', 1, 'Cuire le riz selon le paquet.'),
  ('boeuf-stroganoff-champignons-riz', 2, 'Saisir le bœuf salé dans la moitié du beurre à feu très vif, 2 minutes en deux fois, puis le réserver.'),
  ('boeuf-stroganoff-champignons-riz', 3, 'Faire revenir les oignons émincés et les champignons en lamelles dans le reste du beurre, 8 minutes, jusqu''à ce qu''ils soient dorés.'),
  ('boeuf-stroganoff-champignons-riz', 4, 'Ajouter le paprika, l''eau et le bouillon émietté, puis la crème et la moutarde, et laisser réduire 4 minutes.'),
  ('boeuf-stroganoff-champignons-riz', 5, 'Remettre le bœuf 1 minute, ajouter les cornichons en lamelles et le persil, et servir avec le riz.'),
  ('bortsch-boeuf-betterave', 1, 'Cuire le bœuf dans l''eau froide salée avec le laurier, 1 heure 15 à frémissement en écumant ; le retirer et le couper en morceaux.'),
  ('bortsch-boeuf-betterave', 2, 'Faire revenir l''oignon, la carotte râpée et la moitié de la betterave en bâtonnets dans l''huile, 8 minutes, puis ajouter le concentre de tomate et le vinaigre.'),
  ('bortsch-boeuf-betterave', 3, 'Mettre les pommes de terre en cubes et le chou émincé dans le bouillon et cuire 15 minutes.'),
  ('bortsch-boeuf-betterave', 4, 'Ajouter la poêlée de légumes, le reste de betterave râpée, l''ail et le bœuf, et cuire 15 minutes.'),
  ('bortsch-boeuf-betterave', 5, 'Servir avec une cuillerée de crème et l''aneth ciselé.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('schnitzel-veau-salade-pommes-de-terre', 'rouladen-boeuf-moutarde-cornichons', 'kasespatzle-oignons-frits', 'konigsberger-klopse-sauce-capres', 'golabki-chou-farci-tomate', 'bigos-chou-frais-saucisse-porc', 'lohikeitto-soupe-saumon-aneth', 'farikal-agneau-chou-poivre', 'pytt-i-panna-saucisse-oeuf-betterave', 'stamppot-chou-saucisse-fumee', 'boeuf-stroganoff-champignons-riz', 'bortsch-boeuf-betterave')) <> 135 then
    raise exception 'Lignes d''ingrédients manquantes dans le trente-huitième lot de recettes.';
  end if;
end;
$$;
