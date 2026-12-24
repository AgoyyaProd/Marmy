-- 0138 — Quarante et unième lot de recettes du catalogue (publiées et validées) :
-- Corée : kimchi maison et plats au kimchi ou au gochujang, de 23 à 61 g de protéines par part pour les plats (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot41.py depuis scripts/data/recipes-lot41.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 8 recettes, 97 lignes d'ingrédients, 41 étapes.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('chou-chinois', 'Chou chinois', 'legumes', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('chou chinois', 'chou-chinois'),
  ('choux chinois', 'chou-chinois'),
  ('pe-tsai', 'chou-chinois'),
  ('pe tsai', 'chou-chinois'),
  ('pe-tsaie', 'chou-chinois'),
  ('chou de napa', 'chou-chinois'),
  ('chou napa', 'chou-chinois')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('chou-chinois')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('chou-chinois', 20167, 'Chou chinois pé-tsaï, cru', 16.4, 1.25, 2.1, 0.82, 0.2, 0.042, 0.73, 0.023)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('kimchi-maison-chou-chinois', 'Kimchi maison au chou chinois', 'Le chou chinois salé puis enrobé d''une pâte d''ail, de gingembre, de piment en flocons et de nuoc-mâm, avec du navet, de la carotte et de la ciboulette, laissé fermenter deux jours puis au frais. Un bocal pour toute la semaine.', 'Se garde 1 mois au réfrigérateur ; plus il vieillit, meilleur il est pour la cuisson (jjigae, riz sauté).', 20, 45, 0, array['boulangerie', 'sans-cuisson', 'monde', 'economique']::text[]),
  ('kimchi-jjigae-porc-tofu', 'Kimchi jjigae, ragoût de kimchi au porc et au tofu', 'Le ragoût le plus courant des tables coréennes : du kimchi bien fermenté revenu avec de la poitrine de porc, puis mijoté avec du tofu dans un bouillon relevé au gochujang. Servi avec du riz.', 'Se garde 3 jours au réfrigérateur ; meilleur réchauffé.', 4, 15, 30, array['plat', 'mijote', 'monde', 'economique']::text[]),
  ('kimchi-bokkeumbap-oeuf', 'Kimchi bokkeumbap, riz sauté au kimchi et œuf au plat', 'Le riz sauté des restes : du riz de la veille sauté avec du kimchi, de la poitrine de porc et un peu de gochujang, servi avec un œuf au plat au jaune coulant, du sésame et de la ciboulette.', 'Le riz sauté se garde 1 jour au réfrigérateur ; les œufs, au moment.', 4, 10, 15, array['plat', 'poele', 'monde', 'anti-gaspi', 'express']::text[]),
  ('dakgalbi-poulet-gochujang-chou', 'Dakgalbi, poulet sauté au gochujang, chou et patate douce', 'Le poulet sauté de Chuncheon : des hauts de cuisse marinés au gochujang, à l''ail et au gingembre, sautés en grande poêle avec du chou, de la patate douce et de l''oignon. Servi avec du riz.', 'Se garde 2 jours au réfrigérateur.', 4, 25, 25, array['plat', 'poele', 'monde']::text[]),
  ('jeyuk-bokkeum-porc-gochujang', 'Jeyuk bokkeum, porc sauté au gochujang, riz et salade', 'Le porc épicé des cantines coréennes : de fines tranches d''épaule de porc marinées au gochujang, au gingembre et à l''ail, sautées à feu vif avec de l''oignon et du poireau. À rouler dans des feuilles de salade avec du riz.', 'Se garde 2 jours au réfrigérateur ; le porc mariné cru se congèle 2 mois.', 4, 20, 15, array['plat', 'poele', 'monde']::text[]),
  ('budae-jjigae-saucisses-nouilles', 'Budae jjigae, ragoût coréen aux saucisses, kimchi et nouilles', 'Le « ragoût de l''armée » né après la guerre de Corée : saucisses, jambon, kimchi, tofu et haricots blancs dans un bouillon au gochujang, avec des nouilles et une tranche de cheddar fondue par-dessus. Un plat à partager au milieu de la table.', 'Meilleur tout juste fait ; le bouillon sans les nouilles se garde 2 jours au réfrigérateur.', 4, 15, 20, array['plat', 'mijote', 'monde']::text[]),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'Dak bokkeumtang, poulet mijoté pimenté aux pommes de terre', 'Le poulet braisé rouge de Corée : des morceaux de poulet mijotés avec des pommes de terre, des carottes et de l''oignon dans une sauce au gochujang, au piment et au soja, jusqu''à ce qu''elle épaississe. Servi avec du riz.', 'Se garde 3 jours au réfrigérateur et 2 mois au congélateur.', 4, 20, 40, array['plat', 'mijote', 'monde', 'batch-cooking']::text[]),
  ('saengseon-jorim-cabillaud-navet', 'Jorim de cabillaud au navet, sauce pimentée, riz', 'Le poisson braisé coréen : du navet en rondelles épaisses cuit d''abord dans une sauce au soja, au gochujang et au piment, puis des pavés de cabillaud posés dessus et arrosés jusqu''à ce que la sauce nappe. Servi avec du riz.', 'Se garde 2 jours au réfrigérateur.', 4, 15, 30, array['plat', 'mijote', 'monde']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('kimchi-maison-chou-chinois', 'chou-chinois', 1500, 'g', false, null, 0),
  ('kimchi-maison-chou-chinois', 'sel', 30, 'g', false, 'pour dégorger, rincé ensuite', 1),
  ('kimchi-maison-chou-chinois', 'navet', 200, 'g', false, null, 2),
  ('kimchi-maison-chou-chinois', 'carotte', 1, 'piece', false, null, 3),
  ('kimchi-maison-chou-chinois', 'ciboulette', 40, 'g', false, null, 4),
  ('kimchi-maison-chou-chinois', 'ail', 6, 'piece', false, null, 5),
  ('kimchi-maison-chou-chinois', 'gingembre', 15, 'g', false, null, 6),
  ('kimchi-maison-chou-chinois', 'piment', 30, 'g', false, 'en flocons', 7),
  ('kimchi-maison-chou-chinois', 'nuoc-mam', 3, 'tbsp', false, null, 8),
  ('kimchi-maison-chou-chinois', 'sucre', 15, 'g', false, null, 9),
  ('kimchi-jjigae-porc-tofu', 'kimchi', 400, 'g', false, 'bien fermenté, avec son jus', 0),
  ('kimchi-jjigae-porc-tofu', 'porc-poitrine', 250, 'g', false, 'en fines tranches', 1),
  ('kimchi-jjigae-porc-tofu', 'tofu', 300, 'g', false, 'ferme', 2),
  ('kimchi-jjigae-porc-tofu', 'oignon', 1, 'piece', false, null, 3),
  ('kimchi-jjigae-porc-tofu', 'poireau', 1, 'piece', false, null, 4),
  ('kimchi-jjigae-porc-tofu', 'ail', 2, 'piece', false, null, 5),
  ('kimchi-jjigae-porc-tofu', 'gochujang', 20, 'g', false, null, 6),
  ('kimchi-jjigae-porc-tofu', 'piment', 2, 'g', true, 'en flocons', 7),
  ('kimchi-jjigae-porc-tofu', 'eau', 800, 'ml', false, null, 8),
  ('kimchi-jjigae-porc-tofu', 'huile-sesame', 1, 'tsp', false, null, 9),
  ('kimchi-jjigae-porc-tofu', 'riz-rond', 300, 'g', false, null, 10),
  ('kimchi-bokkeumbap-oeuf', 'riz-rond', 300, 'g', false, 'cuit la veille', 0),
  ('kimchi-bokkeumbap-oeuf', 'kimchi', 250, 'g', false, null, 1),
  ('kimchi-bokkeumbap-oeuf', 'porc-poitrine', 200, 'g', false, 'en petits dés', 2),
  ('kimchi-bokkeumbap-oeuf', 'gochujang', 15, 'g', false, null, 3),
  ('kimchi-bokkeumbap-oeuf', 'sauce-soja', 1, 'tbsp', false, null, 4),
  ('kimchi-bokkeumbap-oeuf', 'huile-sesame', 1, 'tbsp', false, null, 5),
  ('kimchi-bokkeumbap-oeuf', 'oeuf', 4, 'piece', false, null, 6),
  ('kimchi-bokkeumbap-oeuf', 'ciboulette', 10, 'g', false, null, 7),
  ('kimchi-bokkeumbap-oeuf', 'graine-sesame', 5, 'g', false, null, 8),
  ('kimchi-bokkeumbap-oeuf', 'huile-tournesol', 1, 'tbsp', false, null, 9),
  ('dakgalbi-poulet-gochujang-chou', 'poulet-haut-cuisse', 800, 'g', false, 'désossés, en morceaux', 0),
  ('dakgalbi-poulet-gochujang-chou', 'gochujang', 60, 'g', false, null, 1),
  ('dakgalbi-poulet-gochujang-chou', 'sauce-soja', 2, 'tbsp', false, null, 2),
  ('dakgalbi-poulet-gochujang-chou', 'sucre', 15, 'g', false, null, 3),
  ('dakgalbi-poulet-gochujang-chou', 'ail', 4, 'piece', false, null, 4),
  ('dakgalbi-poulet-gochujang-chou', 'gingembre', 10, 'g', false, null, 5),
  ('dakgalbi-poulet-gochujang-chou', 'piment', 3, 'g', false, 'en flocons', 6),
  ('dakgalbi-poulet-gochujang-chou', 'chou-vert', 300, 'g', false, null, 7),
  ('dakgalbi-poulet-gochujang-chou', 'patate-douce', 300, 'g', false, null, 8),
  ('dakgalbi-poulet-gochujang-chou', 'oignon', 1, 'piece', false, null, 9),
  ('dakgalbi-poulet-gochujang-chou', 'poireau', 1, 'piece', false, null, 10),
  ('dakgalbi-poulet-gochujang-chou', 'huile-tournesol', 2, 'tbsp', false, null, 11),
  ('dakgalbi-poulet-gochujang-chou', 'huile-sesame', 1, 'tbsp', false, null, 12),
  ('dakgalbi-poulet-gochujang-chou', 'riz-rond', 300, 'g', false, null, 13),
  ('jeyuk-bokkeum-porc-gochujang', 'porc-epaule', 600, 'g', false, 'en très fines tranches', 0),
  ('jeyuk-bokkeum-porc-gochujang', 'gochujang', 50, 'g', false, null, 1),
  ('jeyuk-bokkeum-porc-gochujang', 'piment', 3, 'g', false, 'en flocons', 2),
  ('jeyuk-bokkeum-porc-gochujang', 'sauce-soja', 2, 'tbsp', false, null, 3),
  ('jeyuk-bokkeum-porc-gochujang', 'sucre', 15, 'g', false, null, 4),
  ('jeyuk-bokkeum-porc-gochujang', 'ail', 4, 'piece', false, null, 5),
  ('jeyuk-bokkeum-porc-gochujang', 'gingembre', 10, 'g', false, null, 6),
  ('jeyuk-bokkeum-porc-gochujang', 'oignon', 1, 'piece', false, null, 7),
  ('jeyuk-bokkeum-porc-gochujang', 'poireau', 1, 'piece', false, null, 8),
  ('jeyuk-bokkeum-porc-gochujang', 'huile-tournesol', 1, 'tbsp', false, null, 9),
  ('jeyuk-bokkeum-porc-gochujang', 'huile-sesame', 1, 'tbsp', false, null, 10),
  ('jeyuk-bokkeum-porc-gochujang', 'graine-sesame', 5, 'g', false, null, 11),
  ('jeyuk-bokkeum-porc-gochujang', 'riz-rond', 300, 'g', false, null, 12),
  ('jeyuk-bokkeum-porc-gochujang', 'salade', 1, 'piece', false, null, 13),
  ('budae-jjigae-saucisses-nouilles', 'saucisse', 4, 'piece', false, null, 0),
  ('budae-jjigae-saucisses-nouilles', 'jambon', 4, 'piece', false, 'tranches', 1),
  ('budae-jjigae-saucisses-nouilles', 'kimchi', 200, 'g', false, null, 2),
  ('budae-jjigae-saucisses-nouilles', 'tofu', 200, 'g', false, null, 3),
  ('budae-jjigae-saucisses-nouilles', 'haricot-blanc', 150, 'g', false, 'égouttés', 4),
  ('budae-jjigae-saucisses-nouilles', 'nouilles-oeufs', 200, 'g', false, null, 5),
  ('budae-jjigae-saucisses-nouilles', 'cheddar', 50, 'g', false, 'en tranches', 6),
  ('budae-jjigae-saucisses-nouilles', 'gochujang', 40, 'g', false, null, 7),
  ('budae-jjigae-saucisses-nouilles', 'piment', 3, 'g', false, 'en flocons', 8),
  ('budae-jjigae-saucisses-nouilles', 'sauce-soja', 2, 'tbsp', false, null, 9),
  ('budae-jjigae-saucisses-nouilles', 'ail', 3, 'piece', false, null, 10),
  ('budae-jjigae-saucisses-nouilles', 'oignon', 1, 'piece', false, null, 11),
  ('budae-jjigae-saucisses-nouilles', 'poireau', 1, 'piece', false, null, 12),
  ('budae-jjigae-saucisses-nouilles', 'eau', 1000, 'ml', false, null, 13),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'poulet-haut-cuisse', 1000, 'g', false, 'en morceaux', 0),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'pomme-de-terre', 500, 'g', false, null, 1),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'carotte', 2, 'piece', false, null, 2),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'oignon', 1, 'piece', false, null, 3),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'gochujang', 50, 'g', false, null, 4),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'piment', 4, 'g', false, 'en flocons', 5),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'sauce-soja', 4, 'tbsp', false, null, 6),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'sucre', 15, 'g', false, null, 7),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'ail', 5, 'piece', false, null, 8),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'gingembre', 10, 'g', false, null, 9),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'eau', 500, 'ml', false, null, 10),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'poireau', 1, 'piece', false, null, 11),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'riz-rond', 300, 'g', false, null, 12),
  ('saengseon-jorim-cabillaud-navet', 'cabillaud', 600, 'g', false, 'en pavés', 0),
  ('saengseon-jorim-cabillaud-navet', 'navet', 400, 'g', false, null, 1),
  ('saengseon-jorim-cabillaud-navet', 'gochujang', 30, 'g', false, null, 2),
  ('saengseon-jorim-cabillaud-navet', 'piment', 3, 'g', false, 'en flocons', 3),
  ('saengseon-jorim-cabillaud-navet', 'sauce-soja', 4, 'tbsp', false, null, 4),
  ('saengseon-jorim-cabillaud-navet', 'sucre', 10, 'g', false, null, 5),
  ('saengseon-jorim-cabillaud-navet', 'ail', 4, 'piece', false, null, 6),
  ('saengseon-jorim-cabillaud-navet', 'gingembre', 10, 'g', false, null, 7),
  ('saengseon-jorim-cabillaud-navet', 'poireau', 1, 'piece', false, null, 8),
  ('saengseon-jorim-cabillaud-navet', 'eau', 300, 'ml', false, null, 9),
  ('saengseon-jorim-cabillaud-navet', 'riz-rond', 300, 'g', false, null, 10)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('kimchi-maison-chou-chinois', 1, 'Couper le chou en morceaux de 4 cm, le mélanger avec le sel et laisser dégorger 2 heures en le retournant toutes les 30 minutes, jusqu''à ce qu''il soit souple.'),
  ('kimchi-maison-chou-chinois', 2, 'Rincer le chou trois fois à l''eau froide et l''égoutter 20 minutes.'),
  ('kimchi-maison-chou-chinois', 3, 'Mixer l''ail, le gingembre, le nuoc-mâm et le sucre, puis mélanger avec le piment en une pâte.'),
  ('kimchi-maison-chou-chinois', 4, 'Mélanger le chou, le navet et la carotte en bâtonnets et la ciboulette en tronçons avec la pâte, avec des gants.'),
  ('kimchi-maison-chou-chinois', 5, 'Tasser dans un bocal propre en laissant 3 cm en haut, fermer et laisser 2 jours à température ambiante, en appuyant chaque jour pour faire remonter le jus, jusqu''à ce qu''il pétille et devienne acidulé.'),
  ('kimchi-maison-chou-chinois', 6, 'Mettre au réfrigérateur : il se mange dès lors et devient plus acide avec le temps.'),
  ('kimchi-jjigae-porc-tofu', 1, 'Cuire le riz selon le paquet.'),
  ('kimchi-jjigae-porc-tofu', 2, 'Faire revenir le porc 4 minutes dans une cocotte, puis ajouter le kimchi en morceaux et cuire 5 minutes, jusqu''à ce qu''il soit translucide.'),
  ('kimchi-jjigae-porc-tofu', 3, 'Ajouter l''oignon émincé, l''ail, le gochujang et le piment, puis l''eau et le jus du kimchi.'),
  ('kimchi-jjigae-porc-tofu', 4, 'Mijoter 15 minutes, puis ajouter le tofu en tranches et le poireau en biais, et cuire encore 5 minutes.'),
  ('kimchi-jjigae-porc-tofu', 5, 'Arroser d''huile de sésame et servir très chaud avec le riz.'),
  ('kimchi-bokkeumbap-oeuf', 1, 'Faire revenir le porc 5 minutes dans une grande poêle, jusqu''à ce qu''il soit doré.'),
  ('kimchi-bokkeumbap-oeuf', 2, 'Ajouter le kimchi haché et cuire 3 minutes.'),
  ('kimchi-bokkeumbap-oeuf', 3, 'Ajouter le riz égrené, le gochujang et la sauce soja, et sauter 5 minutes à feu vif, jusqu''à ce que le riz soit chaud et rouge.'),
  ('kimchi-bokkeumbap-oeuf', 4, 'Cuire les œufs au plat dans l''huile.'),
  ('kimchi-bokkeumbap-oeuf', 5, 'Arroser le riz d''huile de sésame, servir avec un œuf par assiette, la ciboulette et le sésame.'),
  ('dakgalbi-poulet-gochujang-chou', 1, 'Mélanger le gochujang, la sauce soja, le sucre, l''ail et le gingembre râpés et le piment, et en enrober le poulet ; laisser mariner 15 minutes.'),
  ('dakgalbi-poulet-gochujang-chou', 2, 'Cuire le riz selon le paquet.'),
  ('dakgalbi-poulet-gochujang-chou', 3, 'Chauffer l''huile dans une grande sauteuse, ajouter la patate douce en bâtonnets fins et le poulet, et cuire 8 minutes en remuant.'),
  ('dakgalbi-poulet-gochujang-chou', 4, 'Ajouter le chou en gros morceaux, l''oignon et le poireau émincés, et cuire encore 10 minutes, jusqu''à ce que le poulet soit cuit et la patate douce tendre.'),
  ('dakgalbi-poulet-gochujang-chou', 5, 'Arroser d''huile de sésame et servir avec le riz.'),
  ('jeyuk-bokkeum-porc-gochujang', 1, 'Mélanger le gochujang, le piment, la sauce soja, le sucre, l''ail et le gingembre râpés, et en enrober le porc ; laisser mariner 15 minutes.'),
  ('jeyuk-bokkeum-porc-gochujang', 2, 'Cuire le riz selon le paquet.'),
  ('jeyuk-bokkeum-porc-gochujang', 3, 'Saisir le porc dans l''huile très chaude, 5 minutes, en remuant.'),
  ('jeyuk-bokkeum-porc-gochujang', 4, 'Ajouter l''oignon et le poireau émincés, et sauter encore 4 minutes, jusqu''à ce que le porc soit caramélisé.'),
  ('jeyuk-bokkeum-porc-gochujang', 5, 'Arroser d''huile de sésame, parsemer de sésame et servir avec le riz et les feuilles de salade.'),
  ('budae-jjigae-saucisses-nouilles', 1, 'Mélanger le gochujang, le piment, la sauce soja et l''ail râpé.'),
  ('budae-jjigae-saucisses-nouilles', 2, 'Disposer dans une grande sauteuse l''oignon émincé, le kimchi, les saucisses et le jambon en morceaux, le tofu en tranches, les haricots et le poireau en biais.'),
  ('budae-jjigae-saucisses-nouilles', 3, 'Poser la sauce au centre, verser l''eau et porter à ébullition, puis cuire 10 minutes à frémissement.'),
  ('budae-jjigae-saucisses-nouilles', 4, 'Ajouter les nouilles et cuire 4 minutes, jusqu''à ce qu''elles soient tendres.'),
  ('budae-jjigae-saucisses-nouilles', 5, 'Poser le cheddar par-dessus, laisser fondre 1 minute et servir au milieu de la table.'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 1, 'Blanchir le poulet 3 minutes dans l''eau bouillante et l''égoutter.'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 2, 'Mélanger le gochujang, le piment, la sauce soja, le sucre, l''ail et le gingembre râpés avec l''eau.'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 3, 'Mettre le poulet et la sauce dans une cocotte, porter à ébullition et cuire 15 minutes.'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 4, 'Ajouter les pommes de terre et les carottes en gros morceaux et l''oignon, et cuire 20 minutes, jusqu''à ce que les pommes de terre soient tendres et la sauce épaisse.'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 5, 'Ajouter le poireau en tronçons, cuire 2 minutes et servir avec le riz.'),
  ('saengseon-jorim-cabillaud-navet', 1, 'Mélanger le gochujang, le piment, la sauce soja, le sucre, l''ail et le gingembre râpés avec l''eau.'),
  ('saengseon-jorim-cabillaud-navet', 2, 'Mettre le navet en rondelles de 1 cm au fond d''une sauteuse, verser la moitié de la sauce et cuire 12 minutes à couvert, jusqu''à ce qu''il soit presque tendre.'),
  ('saengseon-jorim-cabillaud-navet', 3, 'Cuire le riz selon le paquet.'),
  ('saengseon-jorim-cabillaud-navet', 4, 'Poser le poisson sur le navet, verser le reste de sauce et cuire 10 minutes à feu moyen en l''arrosant, jusqu''à ce que la sauce réduise et nappe le poisson.'),
  ('saengseon-jorim-cabillaud-navet', 5, 'Ajouter le poireau en biais, cuire 1 minute et servir avec le riz.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('kimchi-maison-chou-chinois', 'kimchi-jjigae-porc-tofu', 'kimchi-bokkeumbap-oeuf', 'dakgalbi-poulet-gochujang-chou', 'jeyuk-bokkeum-porc-gochujang', 'budae-jjigae-saucisses-nouilles', 'dak-bokkeumtang-poulet-pomme-de-terre', 'saengseon-jorim-cabillaud-navet')) <> 97 then
    raise exception 'Lignes d''ingrédients manquantes dans le quarante et unième lot de recettes.';
  end if;
end;
$$;

-- Temps d'attente (pousse, repos au frais), compté dans la durée totale.
update public.recipes r set rest_minutes = v.rest
from (values
  ('kimchi-maison-chou-chinois', 2880)
) as v(slug, rest)
where r.slug = v.slug;
