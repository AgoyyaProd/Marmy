-- 0126 — Trente-deuxième lot de recettes du catalogue (publiées et validées) :
-- boissons et douceurs, de 0 à 10 g de protéines par part (boissons) (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot32.py depuis scripts/data/recipes-lot32.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 14 recettes, 76 lignes d'ingrédients, 48 étapes.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('pasteque', 'Pastèque', 'fruits', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('pasteque', 'pasteque'),
  ('pasteques', 'pasteque'),
  ('melon d eau', 'pasteque')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('pasteque')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('pasteque', 13036, 'Pastèque, chair sans peau, sans pépins, crue', 35.4, 0.69, 8.33, 7.9, 0, 0, 0.5, 0)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('limonade-framboise-citron-vert', 'Limonade maison à la framboise et au citron vert', 'Des framboises écrasées avec un peu de sucre et beaucoup de citron vert, allongées d''eau bien fraîche et filtrées. Rose, acidulée et peu sucrée.', 'Se garde 24 heures au réfrigérateur dans une bouteille fermée.', 2, 8, 0, array['boisson', 'sans-cuisson', 'express']::text[]),
  ('jus-pasteque-fraise-menthe', 'Jus de pastèque, fraise et menthe', 'De la pastèque bien froide mixée avec des fraises, un trait de citron vert et quelques feuilles de menthe. Très désaltérant, idéal l''été.', 'Se garde 24 heures au réfrigérateur ; secouer avant de servir.', 2, 6, 0, array['boisson', 'sans-cuisson', 'express']::text[]),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'Jus vert pomme, concombre, épinards et gingembre', 'Une pomme acidulée, du concombre, une poignée d''épinards et un morceau de gingembre, mixés avec un peu d''eau et de citron. Vert vif, frais et un peu piquant.', 'Se garde 24 heures au réfrigérateur dans une bouteille fermée ; il se sépare un peu, secouer avant de boire.', 2, 8, 0, array['boisson', 'sans-cuisson', 'express']::text[]),
  ('jus-carotte-orange-gingembre', 'Jus de carotte, orange et gingembre', 'Des carottes mixées avec du jus d''orange pressée et du gingembre frais, filtrées pour un jus velouté et vitaminé.', 'Se garde 24 heures au réfrigérateur dans une bouteille fermée ; secouer avant de boire.', 2, 10, 0, array['boisson', 'sans-cuisson', 'express', 'economique']::text[]),
  ('lassi-mangue-citron-vert', 'Lassi à la mangue et au citron vert', 'La boisson indienne au yaourt : de la mangue bien mûre mixée avec du yaourt nature, un peu de lait, du citron vert et une pointe de miel. Épais et parfumé.', 'Se garde 24 heures au réfrigérateur ; mélanger avant de servir.', 2, 6, 0, array['boisson', 'petit-dejeuner', 'sans-cuisson', 'monde', 'express']::text[]),
  ('golden-latte-curcuma-gingembre', 'Lait d''or au curcuma, gingembre et cannelle', 'Le golden latte : du lait chauffé doucement avec du curcuma, du gingembre frais, de la cannelle et une pointe de poivre, adouci au miel. Doré et réconfortant.', 'Se garde 24 heures au réfrigérateur ; réchauffer doucement.', 2, 3, 6, array['boisson', 'express', 'economique', 'monde']::text[]),
  ('citronnade-gingembre-miel', 'Citronnade au gingembre et au miel, chaude ou froide', 'Du citron pressé, du gingembre infusé et du miel : à boire chaud en hiver comme une tisane, ou froid avec des glaçons. Se prépare en grande carafe.', 'Se garde 3 jours au réfrigérateur dans une carafe fermée.', 4, 5, 10, array['boisson', 'economique']::text[]),
  ('smoothie-ananas-coco-banane', 'Smoothie ananas, coco et banane', 'Le goût d''une piña colada, sans alcool : de l''ananas frais, une banane, du lait de coco et un trait de citron vert, mixés avec des glaçons.', 'Se garde 12 heures au réfrigérateur ; secouer avant de boire.', 2, 6, 0, array['boisson', 'petit-dejeuner', 'sans-cuisson', 'express']::text[]),
  ('smoothie-vert-kiwi-banane-epinards', 'Smoothie vert kiwi, banane et épinards', 'Deux kiwis, une banane et une poignée d''épinards qu''on ne goûte pas, mixés avec du lait et un peu de miel. Une façon douce de commencer la journée avec des légumes.', 'Se garde 12 heures au réfrigérateur ; secouer avant de boire.', 2, 6, 0, array['boisson', 'petit-dejeuner', 'sans-cuisson', 'express']::text[]),
  ('milkshake-fraise-vanille', 'Milkshake fraise et vanille', 'Des fraises bien mûres, du lait, du fromage blanc et de la vanille, mixés jusqu''à ce que ce soit mousseux. Le milkshake rose, sans glace et peu sucré.', 'Se garde 12 heures au réfrigérateur ; secouer avant de boire.', 2, 5, 0, array['boisson', 'petit-dejeuner', 'sans-cuisson', 'express']::text[]),
  ('eau-aromatisee-concombre-citron-menthe', 'Eau aromatisée au concombre, citron et menthe', 'Une grande carafe d''eau fraîche où infusent des rondelles de concombre et de citron et quelques feuilles de menthe. Sans sucre, pour boire plus dans la journée.', 'Se garde 24 heures au réfrigérateur ; retirer le citron au-delà pour éviter l''amertume.', 4, 5, 0, array['boisson', 'sans-cuisson', 'express', 'economique']::text[]),
  ('chia-pudding-coco-mangue', 'Chia pudding coco et mangue', 'Des graines de chia gonflées toute la nuit dans du lait de coco et du lait, servies avec de la mangue fraîche. Préparé la veille, prêt au réveil.', 'Se garde 3 jours au réfrigérateur en bocaux fermés, sans la mangue.', 2, 8, 0, array['petit-dejeuner', 'sans-cuisson', 'batch-cooking']::text[]),
  ('cookies-avoine-banane-chocolat', 'Cookies moelleux avoine, banane et chocolat', 'Des cookies à base de banane écrasée et de flocons d''avoine, sans beurre ni sucre ajouté, avec des éclats de chocolat noir. Moelleux et prêts en vingt minutes.', 'Se gardent 4 jours dans une boîte fermée.', 12, 10, 12, array['dessert', 'four', 'economique', 'anti-gaspi']::text[]),
  ('barres-avoine-miel-amandes-raisins', 'Barres de céréales avoine, miel, amandes et raisins', 'Des barres maison aux flocons d''avoine, amandes et raisins secs liés au miel et au beurre de cacahuète, à peine cuites. Pour le goûter ou un dessert à emporter.', 'Se gardent 1 semaine dans une boîte fermée.', 10, 10, 20, array['dessert', 'four', 'batch-cooking', 'lunch-box']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('limonade-framboise-citron-vert', 'framboise', 150, 'g', false, 'fraîches ou surgelées', 0),
  ('limonade-framboise-citron-vert', 'citron-vert', 2, 'piece', false, null, 1),
  ('limonade-framboise-citron-vert', 'sucre', 20, 'g', false, null, 2),
  ('limonade-framboise-citron-vert', 'eau', 500, 'ml', false, 'bien froide', 3),
  ('limonade-framboise-citron-vert', 'menthe', null, null, true, null, 4),
  ('jus-pasteque-fraise-menthe', 'pasteque', 500, 'g', false, 'sans peau', 0),
  ('jus-pasteque-fraise-menthe', 'fraise', 150, 'g', false, null, 1),
  ('jus-pasteque-fraise-menthe', 'jus-citron-vert', 1, 'tbsp', false, null, 2),
  ('jus-pasteque-fraise-menthe', 'menthe', 5, 'g', false, null, 3),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'pomme', 2, 'piece', false, 'acidulées', 0),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'concombre', 0.5, 'piece', false, null, 1),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'epinard', 40, 'g', false, null, 2),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'gingembre', 5, 'g', false, null, 3),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'jus-citron', 1, 'tbsp', false, null, 4),
  ('jus-vert-pomme-concombre-epinards-gingembre', 'eau', 200, 'ml', false, null, 5),
  ('jus-carotte-orange-gingembre', 'carotte', 3, 'piece', false, null, 0),
  ('jus-carotte-orange-gingembre', 'orange', 3, 'piece', false, null, 1),
  ('jus-carotte-orange-gingembre', 'gingembre', 10, 'g', false, null, 2),
  ('jus-carotte-orange-gingembre', 'jus-citron', 1, 'tbsp', false, null, 3),
  ('jus-carotte-orange-gingembre', 'eau', 100, 'ml', false, null, 4),
  ('lassi-mangue-citron-vert', 'mangue', 1, 'piece', false, 'bien mûre', 0),
  ('lassi-mangue-citron-vert', 'yaourt', 2, 'piece', false, 'nature', 1),
  ('lassi-mangue-citron-vert', 'lait', 150, 'ml', false, null, 2),
  ('lassi-mangue-citron-vert', 'jus-citron-vert', 1, 'tsp', false, null, 3),
  ('lassi-mangue-citron-vert', 'miel', 10, 'g', true, null, 4),
  ('lassi-mangue-citron-vert', 'cannelle', null, null, true, null, 5),
  ('golden-latte-curcuma-gingembre', 'lait', 500, 'ml', false, 'ou boisson végétale', 0),
  ('golden-latte-curcuma-gingembre', 'curcuma', 2, 'g', false, null, 1),
  ('golden-latte-curcuma-gingembre', 'gingembre', 5, 'g', false, null, 2),
  ('golden-latte-curcuma-gingembre', 'cannelle', 1, 'g', false, null, 3),
  ('golden-latte-curcuma-gingembre', 'miel', 15, 'g', false, null, 4),
  ('golden-latte-curcuma-gingembre', 'poivre', null, null, true, null, 5),
  ('citronnade-gingembre-miel', 'citron', 2, 'piece', false, null, 0),
  ('citronnade-gingembre-miel', 'gingembre', 20, 'g', false, null, 1),
  ('citronnade-gingembre-miel', 'miel', 40, 'g', false, null, 2),
  ('citronnade-gingembre-miel', 'eau', 800, 'ml', false, null, 3),
  ('citronnade-gingembre-miel', 'menthe', null, null, true, null, 4),
  ('smoothie-ananas-coco-banane', 'ananas', 0.5, 'piece', false, null, 0),
  ('smoothie-ananas-coco-banane', 'banane', 1, 'piece', false, null, 1),
  ('smoothie-ananas-coco-banane', 'lait-coco', 100, 'ml', false, null, 2),
  ('smoothie-ananas-coco-banane', 'lait', 150, 'ml', false, null, 3),
  ('smoothie-ananas-coco-banane', 'jus-citron-vert', 1, 'tbsp', false, null, 4),
  ('smoothie-vert-kiwi-banane-epinards', 'kiwi', 2, 'piece', false, null, 0),
  ('smoothie-vert-kiwi-banane-epinards', 'banane', 1, 'piece', false, null, 1),
  ('smoothie-vert-kiwi-banane-epinards', 'epinard', 40, 'g', false, null, 2),
  ('smoothie-vert-kiwi-banane-epinards', 'lait', 250, 'ml', false, null, 3),
  ('smoothie-vert-kiwi-banane-epinards', 'miel', 10, 'g', true, null, 4),
  ('milkshake-fraise-vanille', 'fraise', 200, 'g', false, null, 0),
  ('milkshake-fraise-vanille', 'lait', 300, 'ml', false, null, 1),
  ('milkshake-fraise-vanille', 'fromage-blanc', 100, 'g', false, null, 2),
  ('milkshake-fraise-vanille', 'extrait-vanille', 1, 'tsp', false, null, 3),
  ('milkshake-fraise-vanille', 'sucre', 10, 'g', true, null, 4),
  ('eau-aromatisee-concombre-citron-menthe', 'eau', 1000, 'ml', false, null, 0),
  ('eau-aromatisee-concombre-citron-menthe', 'concombre', 0.5, 'piece', false, null, 1),
  ('eau-aromatisee-concombre-citron-menthe', 'citron', 1, 'piece', false, null, 2),
  ('eau-aromatisee-concombre-citron-menthe', 'menthe', 5, 'g', false, null, 3),
  ('chia-pudding-coco-mangue', 'graine-chia', 40, 'g', false, null, 0),
  ('chia-pudding-coco-mangue', 'lait-coco', 150, 'ml', false, null, 1),
  ('chia-pudding-coco-mangue', 'lait', 150, 'ml', false, null, 2),
  ('chia-pudding-coco-mangue', 'miel', 15, 'g', false, null, 3),
  ('chia-pudding-coco-mangue', 'mangue', 1, 'piece', false, null, 4),
  ('chia-pudding-coco-mangue', 'jus-citron-vert', 1, 'tsp', true, null, 5),
  ('cookies-avoine-banane-chocolat', 'banane', 2, 'piece', false, 'très mûres', 0),
  ('cookies-avoine-banane-chocolat', 'flocon-avoine', 150, 'g', false, null, 1),
  ('cookies-avoine-banane-chocolat', 'chocolat-noir', 50, 'g', false, null, 2),
  ('cookies-avoine-banane-chocolat', 'beurre-cacahuete', 30, 'g', false, null, 3),
  ('cookies-avoine-banane-chocolat', 'cannelle', 1, 'g', false, null, 4),
  ('cookies-avoine-banane-chocolat', 'sel', null, null, true, null, 5),
  ('barres-avoine-miel-amandes-raisins', 'flocon-avoine', 200, 'g', false, null, 0),
  ('barres-avoine-miel-amandes-raisins', 'amande', 60, 'g', false, 'concassées', 1),
  ('barres-avoine-miel-amandes-raisins', 'raisin-sec', 50, 'g', false, null, 2),
  ('barres-avoine-miel-amandes-raisins', 'miel', 80, 'g', false, null, 3),
  ('barres-avoine-miel-amandes-raisins', 'beurre-cacahuete', 60, 'g', false, null, 4),
  ('barres-avoine-miel-amandes-raisins', 'beurre', 20, 'g', false, null, 5),
  ('barres-avoine-miel-amandes-raisins', 'cannelle', 1, 'g', false, null, 6),
  ('barres-avoine-miel-amandes-raisins', 'sel', null, null, true, null, 7)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('limonade-framboise-citron-vert', 1, 'Presser un citron vert et couper l''autre en fines rondelles.'),
  ('limonade-framboise-citron-vert', 2, 'Mixer les framboises avec le sucre, le jus de citron vert et un fond d''eau, 30 secondes, jusqu''à une purée lisse.'),
  ('limonade-framboise-citron-vert', 3, 'Filtrer à travers une passoire fine en appuyant avec une cuillère pour retirer les pépins.'),
  ('limonade-framboise-citron-vert', 4, 'Allonger avec le reste d''eau froide, goûter, et servir avec les rondelles de citron vert et la menthe.'),
  ('jus-pasteque-fraise-menthe', 1, 'Couper la pastèque en morceaux en retirant les pépins noirs, et équeuter les fraises.'),
  ('jus-pasteque-fraise-menthe', 2, 'Mixer la pastèque, les fraises, le jus de citron vert et la menthe 30 à 45 secondes, jusqu''à ce que ce soit lisse.'),
  ('jus-pasteque-fraise-menthe', 3, 'Filtrer pour un jus plus fluide, et servir très frais.'),
  ('jus-vert-pomme-concombre-epinards-gingembre', 1, 'Laver les pommes et le concombre, retirer le cœur des pommes et tout couper en morceaux.'),
  ('jus-vert-pomme-concombre-epinards-gingembre', 2, 'Mixer avec les épinards, le gingembre épluché, le jus de citron et l''eau 60 secondes, jusqu''à ce que ce soit lisse.'),
  ('jus-vert-pomme-concombre-epinards-gingembre', 3, 'Filtrer à travers une passoire fine en appuyant bien, et servir frais.'),
  ('jus-carotte-orange-gingembre', 1, 'Éplucher les carottes et les couper en petits tronçons ; presser les oranges.'),
  ('jus-carotte-orange-gingembre', 2, 'Mixer les carottes avec le jus d''orange, le gingembre épluché, le jus de citron et l''eau 60 à 90 secondes, jusqu''à ce que ce soit très lisse.'),
  ('jus-carotte-orange-gingembre', 3, 'Filtrer à travers une passoire fine en appuyant bien, et servir frais.'),
  ('lassi-mangue-citron-vert', 1, 'Éplucher la mangue et couper la chair en morceaux autour du noyau.'),
  ('lassi-mangue-citron-vert', 2, 'Mixer la mangue avec les yaourts, le lait, le jus de citron vert et le miel 40 secondes, jusqu''à ce que ce soit lisse et mousseux.'),
  ('lassi-mangue-citron-vert', 3, 'Servir bien frais, saupoudré d''une pincée de cannelle.'),
  ('golden-latte-curcuma-gingembre', 1, 'Chauffer le lait avec le curcuma, le gingembre râpé, la cannelle et une pincée de poivre, 5 minutes à feu doux en fouettant, sans laisser bouillir.'),
  ('golden-latte-curcuma-gingembre', 2, 'Hors du feu, ajouter le miel et fouetter vivement pour faire mousser.'),
  ('golden-latte-curcuma-gingembre', 3, 'Filtrer si on veut retirer le gingembre, et servir chaud.'),
  ('citronnade-gingembre-miel', 1, 'Éplucher le gingembre et le couper en fines lamelles.'),
  ('citronnade-gingembre-miel', 2, 'Porter l''eau à frémissement avec le gingembre et laisser infuser 10 minutes hors du feu.'),
  ('citronnade-gingembre-miel', 3, 'Ajouter le jus des citrons et le miel, et mélanger jusqu''à ce que le miel soit dissous.'),
  ('citronnade-gingembre-miel', 4, 'Servir chaud, ou laisser refroidir et servir avec des glaçons et de la menthe.'),
  ('smoothie-ananas-coco-banane', 1, 'Éplucher l''ananas, retirer le cœur et couper la chair en morceaux ; couper la banane en rondelles.'),
  ('smoothie-ananas-coco-banane', 2, 'Mixer l''ananas, la banane, le lait de coco, le lait et le jus de citron vert avec quelques glaçons, 45 secondes, jusqu''à ce que ce soit lisse.'),
  ('smoothie-ananas-coco-banane', 3, 'Servir aussitôt, bien frais.'),
  ('smoothie-vert-kiwi-banane-epinards', 1, 'Éplucher les kiwis et la banane et les couper en morceaux.'),
  ('smoothie-vert-kiwi-banane-epinards', 2, 'Verser le lait dans le blender, puis ajouter les fruits, les épinards et le miel.'),
  ('smoothie-vert-kiwi-banane-epinards', 3, 'Mixer 45 à 60 secondes, jusqu''à ce qu''il ne reste aucun morceau de feuille, et servir frais.'),
  ('milkshake-fraise-vanille', 1, 'Équeuter les fraises et les couper en deux.'),
  ('milkshake-fraise-vanille', 2, 'Mixer le lait, le fromage blanc, la vanille, le sucre et les fraises 40 secondes, jusqu''à ce que ce soit lisse et mousseux.'),
  ('milkshake-fraise-vanille', 3, 'Servir aussitôt, bien frais.'),
  ('eau-aromatisee-concombre-citron-menthe', 1, 'Couper le concombre et le citron en fines rondelles.'),
  ('eau-aromatisee-concombre-citron-menthe', 2, 'Les mettre dans une carafe avec les feuilles de menthe et couvrir d''eau froide.'),
  ('eau-aromatisee-concombre-citron-menthe', 3, 'Laisser infuser au moins 30 minutes au réfrigérateur avant de servir.'),
  ('chia-pudding-coco-mangue', 1, 'Mélanger les graines de chia, le lait de coco, le lait et le miel dans un bocal.'),
  ('chia-pudding-coco-mangue', 2, 'Mélanger à nouveau après 5 minutes pour éviter les grumeaux, puis couvrir et laisser au réfrigérateur toute la nuit, jusqu''à une texture de crème épaisse.'),
  ('chia-pudding-coco-mangue', 3, 'Au moment de servir, couper la mangue en dés, l''arroser de citron vert et la poser sur le pudding.'),
  ('cookies-avoine-banane-chocolat', 1, 'Préchauffer le four à 180 °C et couvrir une plaque de papier cuisson.'),
  ('cookies-avoine-banane-chocolat', 2, 'Écraser les bananes à la fourchette avec le beurre de cacahuète jusqu''à une purée.'),
  ('cookies-avoine-banane-chocolat', 3, 'Ajouter les flocons, la cannelle, une pincée de sel et le chocolat haché, et mélanger.'),
  ('cookies-avoine-banane-chocolat', 4, 'Former douze petits tas aplatis sur la plaque.'),
  ('cookies-avoine-banane-chocolat', 5, 'Cuire 10 à 12 minutes, jusqu''à ce que les bords soient dorés ; ils durcissent un peu en refroidissant.'),
  ('barres-avoine-miel-amandes-raisins', 1, 'Préchauffer le four à 170 °C et chemiser un moule carré de papier cuisson.'),
  ('barres-avoine-miel-amandes-raisins', 2, 'Faire fondre le miel, le beurre de cacahuète et le beurre 2 minutes à feu doux, jusqu''à ce que ce soit lisse.'),
  ('barres-avoine-miel-amandes-raisins', 3, 'Mélanger avec les flocons, les amandes, les raisins, la cannelle et une pincée de sel.'),
  ('barres-avoine-miel-amandes-raisins', 4, 'Tasser fermement dans le moule avec le dos d''une cuillère.'),
  ('barres-avoine-miel-amandes-raisins', 5, 'Cuire 18 à 20 minutes, jusqu''à ce que les bords soient dorés, puis laisser refroidir complètement avant de couper en barres.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('limonade-framboise-citron-vert', 'jus-pasteque-fraise-menthe', 'jus-vert-pomme-concombre-epinards-gingembre', 'jus-carotte-orange-gingembre', 'lassi-mangue-citron-vert', 'golden-latte-curcuma-gingembre', 'citronnade-gingembre-miel', 'smoothie-ananas-coco-banane', 'smoothie-vert-kiwi-banane-epinards', 'milkshake-fraise-vanille', 'eau-aromatisee-concombre-citron-menthe', 'chia-pudding-coco-mangue', 'cookies-avoine-banane-chocolat', 'barres-avoine-miel-amandes-raisins')) <> 76 then
    raise exception 'Lignes d''ingrédients manquantes dans le trente-deuxième lot de recettes.';
  end if;
end;
$$;

-- Boissons déjà au catalogue : elles entrent aussi dans la case boisson.
update public.recipes set tags = array_append(tags, 'boisson')
where slug in ('smoothie-fraise-fromage-blanc-avoine', 'milkshake-banane-cacahuete', 'smoothie-myrtilles-chia-cannelle', 'smoothie-pomme-cannelle-vanille', 'chocolat-chaud-cacao-maison') and not ('boisson' = any(tags));

do $$
begin
  if (select count(*) from public.recipes
      where 'boisson' = any(tags) and slug in ('smoothie-fraise-fromage-blanc-avoine', 'milkshake-banane-cacahuete', 'smoothie-myrtilles-chia-cannelle', 'smoothie-pomme-cannelle-vanille', 'chocolat-chaud-cacao-maison')) <> 5 then
    raise exception 'Boissons existantes introuvables.';
  end if;
end;
$$;
