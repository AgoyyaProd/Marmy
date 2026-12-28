-- 0163 — Recettes remises dans leur version d'origine : recettes du monde, suite.
-- Fichier GÉNÉRÉ par scripts/generate-recipes-fix7.py depuis scripts/data/recipes-fix7.py.
-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite
-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.
-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.
-- 12 recettes, 132 lignes d'ingrédients, 61 étapes, 7 nouveaux ingrédients.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('rhum', 'Rhum', 'boissons', 'volume', 0.94, null),
  ('kecap-manis', 'Kecap manis (sauce soja sucrée)', 'condiments', 'mass', null, null),
  ('riz-gluant', 'Riz gluant', 'feculents', 'mass', null, null),
  ('citron-confit', 'Citron confit au sel', 'condiments', 'mass', null, null),
  ('pate-aji-amarillo', 'Pâte d''ají amarillo', 'condiments', 'mass', null, null),
  ('citronnelle', 'Citronnelle fraîche', 'epices_herbes', 'mass', null, null),
  ('eau-fleur-oranger', 'Eau de fleur d''oranger', 'epicerie_sucree', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('rhum', 'rhum'),
  ('rhum ambre', 'rhum'),
  ('rhum brun', 'rhum'),
  ('rhum blanc', 'rhum'),
  ('rhum agricole', 'rhum'),
  ('rum', 'rhum'),
  ('kecap manis', 'kecap-manis'),
  ('ketjap manis', 'kecap-manis'),
  ('sauce soja sucree', 'kecap-manis'),
  ('sweet soy sauce', 'kecap-manis'),
  ('riz gluant', 'riz-gluant'),
  ('riz glutineux', 'riz-gluant'),
  ('sticky rice', 'riz-gluant'),
  ('riz collant', 'riz-gluant'),
  ('citron confit', 'citron-confit'),
  ('citrons confits', 'citron-confit'),
  ('citron beldi', 'citron-confit'),
  ('citron confit au sel', 'citron-confit'),
  ('aji amarillo', 'pate-aji-amarillo'),
  ('pate d aji amarillo', 'pate-aji-amarillo'),
  ('piment jaune du perou', 'pate-aji-amarillo'),
  ('aji amarillo paste', 'pate-aji-amarillo'),
  ('citronnelle', 'citronnelle'),
  ('tige de citronnelle', 'citronnelle'),
  ('lemongrass', 'citronnelle'),
  ('verveine des indes', 'citronnelle'),
  ('eau de fleur d oranger', 'eau-fleur-oranger'),
  ('fleur d oranger', 'eau-fleur-oranger'),
  ('eau de fleurs d oranger', 'eau-fleur-oranger')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.allergen from (values
  ('kecap-manis', 'soy'),
  ('kecap-manis', 'gluten')
) as v(slug, allergen) join public.ingredients i on i.slug = v.slug;

-- Prix : catégorie Open Prices vérifiée (relevés en France, hors promotion, 365 jours),
-- sinon saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, v.kind, v.tags, v.approximate from (values
  ('rhum', 'product', array['en:rums']::text[], false),
  ('kecap-manis', 'none', array[]::text[], false),
  ('riz-gluant', 'none', array[]::text[], false),
  ('citron-confit', 'none', array[]::text[], false),
  ('pate-aji-amarillo', 'none', array[]::text[], false),
  ('citronnelle', 'none', array[]::text[], false),
  ('eau-fleur-oranger', 'none', array[]::text[], false)
) as v(slug, kind, tags, approximate) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('rhum', 1004, 'Rhum', 234.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0025)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

-- Absents de Ciqual : médiane des produits référencés sur Open Food Facts (ODbL), pour 100 g.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('kecap-manis', 228.0, 3.35, 52.05, 48.0, 0.1, 0.06, 0.0, 5.95, 'Médiane de 52 kecap manis référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sucres sur 50, fibres sur 24, sel sur 48.'),
  ('riz-gluant', 355.0, 6.55, 80.0, 0.0, 0.75, 0.2, 0.8, 0.0, 'Médiane de 40 riz gluants crus référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 24, sel sur 34.'),
  ('citron-confit', 30.0, 0.7, 3.25, 1.52, 0.4, 0.08, 3.3, 6.0, 'Médiane de 42 citrons confits au sel référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 10.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;

update public.recipes r set slug = v.slug, title = v.title, description = v.description,
  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,
  rest_minutes = v.rest, tags = v.tags
from (values
  ('aji-de-gallina-poulet-creme-noix', 'aji-de-gallina-poulet-creme-noix', 'Ají de gallina, poulet effiloché en crème pimentée aux noix', 'Le plat réconfortant de Lima : du poulet poché et effiloché dans une crème de pain, de lait, de noix et de parmesan, colorée à l''ají amarillo, le piment jaune du Pérou. Servi avec du riz, des pommes de terre, des œufs durs et des olives.', 'Se garde 3 jours au réfrigérateur ; détendre avec un peu de lait.', 4, 30, 45, array['plat', 'mijote', 'monde']::text[], 0),
  ('ananas-roti-vanille-sucre-roux', 'ananas-roti-vanille-sucre-roux', 'Ananas rôti à la vanille et au sucre roux', 'Le dessert simple des tables créoles : un ananas entier épluché, rôti au four en l''arrosant d''un caramel au beurre, au sucre roux, à la vanille et à la cannelle, jusqu''à ce qu''il soit doré et fondant, flambé au rhum, avec de la noix de coco grillée.', 'Se garde 2 jours au réfrigérateur.', 4, 15, 40, array['dessert', 'four', 'monde']::text[], 0),
  ('ayam-bakar-poulet-grille-soja-sucre', 'ayam-bakar-poulet-grille-soja-sucre', 'Ayam bakar, poulet grillé à la sauce soja sucrée', 'Le poulet grillé de Java : des cuisses précuites dans un bouillon épicé à l''ail et au curcuma, puis laquées de kecap manis, la sauce soja sucrée indonésienne, et grillées. Servi avec du riz, du sambal et des légumes.', 'Se garde 3 jours au réfrigérateur.', 4, 20, 55, array['plat', 'four', 'mijote', 'monde']::text[], 0),
  ('bobo-crevettes-manioc-coco', 'bobo-crevettes-manioc-coco', 'Bobó de camarão, crevettes dans une crème de manioc au coco', 'Le plat de Bahia : des crevettes cuites dans une crème de manioc mixé au lait de coco, avec de la tomate, du poivron, de l''oignon et de la coriandre, liée à l''huile de palme rouge.', 'Se garde 2 jours au réfrigérateur.', 4, 25, 35, array['plat', 'mijote', 'monde']::text[], 0),
  ('boulettes-suedoises-sauce-creme-puree', 'boulettes-suedoises-sauce-creme-puree', 'Boulettes suédoises sauce crème, purée et confiture d''airelles', 'Les köttbullar : des boulettes de bœuf et de porc à la chapelure, dorées à la poêle et nappées d''une sauce brune à la crème. Servies avec une purée et de la confiture d''airelles.', 'Se garde 3 jours au réfrigérateur ; les boulettes crues se congèlent 3 mois.', 4, 30, 30, array['plat', 'poele', 'monde']::text[], 0),
  ('com-tam-cote-porc-oeuf', 'com-tam-cote-porc-oeuf', 'Cơm tấm, côte de porc grillée, riz et œuf au plat', 'Le plat de rue de Saïgon : une côte de porc marinée à la citronnelle, à l''ail, à l''échalote et au miel, grillée et servie sur du riz avec un œuf au plat, du concombre, de la tomate et une sauce nuoc-mâm.', 'Les côtes marinées crues se gardent 24 heures ; cuites, 2 jours au réfrigérateur.', 4, 20, 25, array['plat', 'poele', 'monde', 'economique']::text[], 30),
  ('kibbeh-four-boulgour-boeuf-noix', 'kibbeh-four-boulgour-boeuf-noix', 'Kibbeh au four, gratin libanais de boulgour et d''agneau aux pignons', 'La kibbeh des familles libanaises, qu''on cuit en plaque pour aller plus vite : une pâte de boulgour et de viande hachée en deux couches, autour d''une farce d''agneau à l''oignon, à la cannelle et aux pignons, quadrillée et dorée au four. Avec une salade au yaourt.', 'Se garde 3 jours au réfrigérateur et 2 mois au congélateur.', 4, 35, 40, array['plat', 'four', 'monde']::text[], 15),
  ('mhalbi-creme-riz-cannelle', 'mhalbi-creme-riz-cannelle', 'Mhalbi, crème lactée à la cannelle et aux amandes', 'La crème lactée des fêtes en Algérie et au Maroc : du lait sucré épaissi à la farine de riz et parfumé à l''eau de fleur d''oranger, versé en coupelles, refroidi jusqu''à prendre et décoré de cannelle et d''amandes grillées.', 'Se garde 3 jours au réfrigérateur.', 6, 10, 15, array['dessert', 'monde']::text[], 120),
  ('poulet-braise-moutarde-sauce-crudites', 'poulet-braise-moutarde-sauce-crudites', 'Poulet braisé à l''ivoirienne, sauce crudités, attiéké', 'Le poulet des maquis d''Abidjan : des cuisses marinées à l''oignon, à l''ail, au gingembre, à la moutarde et au piment, grillées jusqu''à ce que la peau soit croustillante, servies avec une sauce crue de tomates, d''oignon et de concombre au citron, et de l''attiéké.', 'Le poulet se garde 3 jours au réfrigérateur ; la sauce crudités, 1 jour.', 4, 20, 45, array['plat', 'four', 'monde']::text[], 60),
  ('riz-coco-mangue', 'riz-coco-mangue', 'Riz gluant au lait de coco et mangue', 'Le dessert des marchés thaïlandais : un riz gluant cuit à la vapeur puis imbibé d''un lait de coco sucré et salé, servi tiède avec de la mangue bien mûre et une sauce coco.', 'Se garde 1 jour au réfrigérateur ; la mangue, au moment.', 4, 15, 30, array['dessert', 'monde']::text[], 260),
  ('tajine-agneau-petits-pois-artichauts', 'tajine-agneau-petits-pois-artichauts', 'Tajine d''agneau aux petits pois et aux artichauts', 'Le tajine du printemps marocain : de l''agneau mijoté au gingembre, au curcuma et à l''ail, avec des fonds d''artichauts, des petits pois et du citron confit ajoutés en fin de cuisson.', 'Se garde 3 jours au réfrigérateur et 3 mois au congélateur.', 4, 25, 110, array['plat', 'mijote', 'monde']::text[], 0),
  ('tibs-boeuf-saute-ethiopien', 'tibs-boeuf-saute-ethiopien', 'Tibs, bœuf sauté à l''éthiopienne', 'Le plat de fête d''Éthiopie : des morceaux de bœuf saisis avec de l''oignon, de la tomate, du poivron et du piment, parfumés d''un beurre épicé au gingembre, à l''ail et au cumin, relevé de berbéré.', 'Se garde 2 jours au réfrigérateur.', 4, 20, 20, array['plat', 'poele', 'monde']::text[], 0)
) as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)
where r.slug = v.old_slug and r.household_id is null;

do $$
begin
  if (select count(*) from public.recipes where slug in ('aji-de-gallina-poulet-creme-noix', 'ananas-roti-vanille-sucre-roux', 'ayam-bakar-poulet-grille-soja-sucre', 'bobo-crevettes-manioc-coco', 'boulettes-suedoises-sauce-creme-puree', 'com-tam-cote-porc-oeuf', 'kibbeh-four-boulgour-boeuf-noix', 'mhalbi-creme-riz-cannelle', 'poulet-braise-moutarde-sauce-crudites', 'riz-coco-mangue', 'tajine-agneau-petits-pois-artichauts', 'tibs-boeuf-saute-ethiopien') and household_id is null) <> 12 then
    raise exception 'Recette à corriger introuvable.';
  end if;
end;
$$;

delete from public.recipe_ingredients ri using public.recipes r
where r.id = ri.recipe_id and r.household_id is null and r.slug in ('aji-de-gallina-poulet-creme-noix', 'ananas-roti-vanille-sucre-roux', 'ayam-bakar-poulet-grille-soja-sucre', 'bobo-crevettes-manioc-coco', 'boulettes-suedoises-sauce-creme-puree', 'com-tam-cote-porc-oeuf', 'kibbeh-four-boulgour-boeuf-noix', 'mhalbi-creme-riz-cannelle', 'poulet-braise-moutarde-sauce-crudites', 'riz-coco-mangue', 'tajine-agneau-petits-pois-artichauts', 'tibs-boeuf-saute-ethiopien');

delete from public.recipe_steps st using public.recipes r
where r.id = st.recipe_id and r.household_id is null and r.slug in ('aji-de-gallina-poulet-creme-noix', 'ananas-roti-vanille-sucre-roux', 'ayam-bakar-poulet-grille-soja-sucre', 'bobo-crevettes-manioc-coco', 'boulettes-suedoises-sauce-creme-puree', 'com-tam-cote-porc-oeuf', 'kibbeh-four-boulgour-boeuf-noix', 'mhalbi-creme-riz-cannelle', 'poulet-braise-moutarde-sauce-crudites', 'riz-coco-mangue', 'tajine-agneau-petits-pois-artichauts', 'tibs-boeuf-saute-ethiopien');

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('aji-de-gallina-poulet-creme-noix', 'poulet-filet', 550, 'g', false, null, 0),
  ('aji-de-gallina-poulet-creme-noix', 'pain-de-mie', 120, 'g', false, null, 1),
  ('aji-de-gallina-poulet-creme-noix', 'lait', 300, 'ml', false, null, 2),
  ('aji-de-gallina-poulet-creme-noix', 'noix', 50, 'g', false, null, 3),
  ('aji-de-gallina-poulet-creme-noix', 'parmesan', 40, 'g', false, 'râpé', 4),
  ('aji-de-gallina-poulet-creme-noix', 'oignon', 2, 'piece', false, null, 5),
  ('aji-de-gallina-poulet-creme-noix', 'ail', 3, 'piece', false, null, 6),
  ('aji-de-gallina-poulet-creme-noix', 'pate-aji-amarillo', 60, 'g', false, null, 7),
  ('aji-de-gallina-poulet-creme-noix', 'huile-tournesol', 2, 'tbsp', false, null, 8),
  ('aji-de-gallina-poulet-creme-noix', 'oeuf', 4, 'piece', false, null, 9),
  ('aji-de-gallina-poulet-creme-noix', 'olive', 40, 'g', false, 'noires', 10),
  ('aji-de-gallina-poulet-creme-noix', 'pomme-de-terre', 400, 'g', false, null, 11),
  ('aji-de-gallina-poulet-creme-noix', 'riz', 200, 'g', false, null, 12),
  ('ananas-roti-vanille-sucre-roux', 'ananas', 1, 'piece', false, null, 0),
  ('ananas-roti-vanille-sucre-roux', 'sucre-roux', 50, 'g', false, null, 1),
  ('ananas-roti-vanille-sucre-roux', 'beurre', 30, 'g', false, null, 2),
  ('ananas-roti-vanille-sucre-roux', 'extrait-vanille', 1, 'tsp', false, null, 3),
  ('ananas-roti-vanille-sucre-roux', 'cannelle', 1, 'g', false, null, 4),
  ('ananas-roti-vanille-sucre-roux', 'rhum', 40, 'ml', false, 'ambré', 5),
  ('ananas-roti-vanille-sucre-roux', 'noix-coco-rapee', 20, 'g', false, null, 6),
  ('ayam-bakar-poulet-grille-soja-sucre', 'poulet-cuisse', 4, 'piece', false, null, 0),
  ('ayam-bakar-poulet-grille-soja-sucre', 'ail', 4, 'piece', false, null, 1),
  ('ayam-bakar-poulet-grille-soja-sucre', 'echalote', 3, 'piece', false, null, 2),
  ('ayam-bakar-poulet-grille-soja-sucre', 'gingembre', 20, 'g', false, null, 3),
  ('ayam-bakar-poulet-grille-soja-sucre', 'curcuma', 2, 'g', false, null, 4),
  ('ayam-bakar-poulet-grille-soja-sucre', 'coriandre', 15, 'g', false, null, 5),
  ('ayam-bakar-poulet-grille-soja-sucre', 'eau', 500, 'ml', false, null, 6),
  ('ayam-bakar-poulet-grille-soja-sucre', 'kecap-manis', 100, 'g', false, null, 7),
  ('ayam-bakar-poulet-grille-soja-sucre', 'piment', 2, 'g', false, null, 8),
  ('ayam-bakar-poulet-grille-soja-sucre', 'jus-citron-vert', 2, 'tbsp', false, null, 9),
  ('ayam-bakar-poulet-grille-soja-sucre', 'haricot-vert', 300, 'g', false, null, 10),
  ('ayam-bakar-poulet-grille-soja-sucre', 'riz-jasmin', 300, 'g', false, null, 11),
  ('bobo-crevettes-manioc-coco', 'crevette', 600, 'g', false, 'décortiquées', 0),
  ('bobo-crevettes-manioc-coco', 'manioc', 500, 'g', false, null, 1),
  ('bobo-crevettes-manioc-coco', 'lait-coco', 400, 'ml', false, null, 2),
  ('bobo-crevettes-manioc-coco', 'oignon', 1, 'piece', false, null, 3),
  ('bobo-crevettes-manioc-coco', 'ail', 3, 'piece', false, null, 4),
  ('bobo-crevettes-manioc-coco', 'tomate', 2, 'piece', false, null, 5),
  ('bobo-crevettes-manioc-coco', 'poivron', 1, 'piece', false, null, 6),
  ('bobo-crevettes-manioc-coco', 'coriandre', 20, 'g', false, null, 7),
  ('bobo-crevettes-manioc-coco', 'jus-citron-vert', 2, 'tbsp', false, null, 8),
  ('bobo-crevettes-manioc-coco', 'huile-palme-rouge', 30, 'g', false, null, 9),
  ('bobo-crevettes-manioc-coco', 'riz', 220, 'g', false, null, 10),
  ('boulettes-suedoises-sauce-creme-puree', 'boeuf-hache', 300, 'g', false, null, 0),
  ('boulettes-suedoises-sauce-creme-puree', 'porc', 200, 'g', false, 'haché', 1),
  ('boulettes-suedoises-sauce-creme-puree', 'chapelure', 40, 'g', false, null, 2),
  ('boulettes-suedoises-sauce-creme-puree', 'lait', 210, 'ml', false, 'dont un peu pour la chapelure', 3),
  ('boulettes-suedoises-sauce-creme-puree', 'oeuf', 1, 'piece', false, null, 4),
  ('boulettes-suedoises-sauce-creme-puree', 'oignon', 1, 'piece', false, null, 5),
  ('boulettes-suedoises-sauce-creme-puree', 'beurre', 30, 'g', false, null, 6),
  ('boulettes-suedoises-sauce-creme-puree', 'farine', 15, 'g', false, null, 7),
  ('boulettes-suedoises-sauce-creme-puree', 'bouillon-boeuf', 1, 'piece', false, null, 8),
  ('boulettes-suedoises-sauce-creme-puree', 'eau', 300, 'ml', false, null, 9),
  ('boulettes-suedoises-sauce-creme-puree', 'creme', 150, 'ml', false, null, 10),
  ('boulettes-suedoises-sauce-creme-puree', 'sauce-soja', 1, 'tsp', false, null, 11),
  ('boulettes-suedoises-sauce-creme-puree', 'pomme-de-terre', 900, 'g', false, null, 12),
  ('boulettes-suedoises-sauce-creme-puree', 'confiture-airelle', 80, 'g', false, null, 13),
  ('com-tam-cote-porc-oeuf', 'porc-cote', 4, 'piece', false, null, 0),
  ('com-tam-cote-porc-oeuf', 'citronnelle', 30, 'g', false, '2 tiges', 1),
  ('com-tam-cote-porc-oeuf', 'ail', 4, 'piece', false, null, 2),
  ('com-tam-cote-porc-oeuf', 'echalote', 2, 'piece', false, null, 3),
  ('com-tam-cote-porc-oeuf', 'miel', 2, 'tbsp', false, null, 4),
  ('com-tam-cote-porc-oeuf', 'nuoc-mam', 5, 'tbsp', false, null, 5),
  ('com-tam-cote-porc-oeuf', 'sauce-soja', 1, 'tbsp', false, null, 6),
  ('com-tam-cote-porc-oeuf', 'riz-jasmin', 300, 'g', false, null, 7),
  ('com-tam-cote-porc-oeuf', 'oeuf', 4, 'piece', false, null, 8),
  ('com-tam-cote-porc-oeuf', 'concombre', 1, 'piece', false, null, 9),
  ('com-tam-cote-porc-oeuf', 'tomate', 2, 'piece', false, null, 10),
  ('com-tam-cote-porc-oeuf', 'sucre', 20, 'g', false, null, 11),
  ('com-tam-cote-porc-oeuf', 'jus-citron-vert', 2, 'tbsp', false, null, 12),
  ('com-tam-cote-porc-oeuf', 'eau', 100, 'ml', false, null, 13),
  ('com-tam-cote-porc-oeuf', 'huile-tournesol', 2, 'tbsp', false, null, 14),
  ('kibbeh-four-boulgour-boeuf-noix', 'boulgour', 200, 'g', false, 'fin', 0),
  ('kibbeh-four-boulgour-boeuf-noix', 'agneau', 600, 'g', false, 'haché, dont 250 g pour la farce', 1),
  ('kibbeh-four-boulgour-boeuf-noix', 'oignon', 2, 'piece', false, null, 2),
  ('kibbeh-four-boulgour-boeuf-noix', 'cumin', 2, 'g', false, null, 3),
  ('kibbeh-four-boulgour-boeuf-noix', 'cannelle', 2, 'g', false, null, 4),
  ('kibbeh-four-boulgour-boeuf-noix', 'pignon', 40, 'g', false, null, 5),
  ('kibbeh-four-boulgour-boeuf-noix', 'huile-olive', 4, 'tbsp', false, null, 6),
  ('kibbeh-four-boulgour-boeuf-noix', 'yaourt', 2, 'piece', false, null, 7),
  ('kibbeh-four-boulgour-boeuf-noix', 'concombre', 1, 'piece', false, null, 8),
  ('kibbeh-four-boulgour-boeuf-noix', 'menthe', 10, 'g', false, null, 9),
  ('mhalbi-creme-riz-cannelle', 'lait', 1000, 'ml', false, null, 0),
  ('mhalbi-creme-riz-cannelle', 'farine-riz', 70, 'g', false, null, 1),
  ('mhalbi-creme-riz-cannelle', 'sucre', 90, 'g', false, null, 2),
  ('mhalbi-creme-riz-cannelle', 'eau-fleur-oranger', 15, 'g', false, 'une cuillère à soupe', 3),
  ('mhalbi-creme-riz-cannelle', 'cannelle', 1, 'g', false, null, 4),
  ('mhalbi-creme-riz-cannelle', 'amande', 30, 'g', false, null, 5),
  ('poulet-braise-moutarde-sauce-crudites', 'poulet-cuisse', 4, 'piece', false, null, 0),
  ('poulet-braise-moutarde-sauce-crudites', 'oignon', 2, 'piece', false, null, 1),
  ('poulet-braise-moutarde-sauce-crudites', 'ail', 4, 'piece', false, null, 2),
  ('poulet-braise-moutarde-sauce-crudites', 'gingembre', 20, 'g', false, null, 3),
  ('poulet-braise-moutarde-sauce-crudites', 'moutarde', 30, 'g', false, null, 4),
  ('poulet-braise-moutarde-sauce-crudites', 'piment', 2, 'g', false, null, 5),
  ('poulet-braise-moutarde-sauce-crudites', 'jus-citron', 4, 'tbsp', false, null, 6),
  ('poulet-braise-moutarde-sauce-crudites', 'huile-tournesol', 2, 'tbsp', false, null, 7),
  ('poulet-braise-moutarde-sauce-crudites', 'tomate', 3, 'piece', false, null, 8),
  ('poulet-braise-moutarde-sauce-crudites', 'concombre', 1, 'piece', false, null, 9),
  ('poulet-braise-moutarde-sauce-crudites', 'persil', 15, 'g', false, null, 10),
  ('poulet-braise-moutarde-sauce-crudites', 'attieke', 220, 'g', false, 'déshydraté', 11),
  ('riz-coco-mangue', 'riz-gluant', 200, 'g', false, null, 0),
  ('riz-coco-mangue', 'lait-coco', 400, 'ml', false, null, 1),
  ('riz-coco-mangue', 'sucre', 70, 'g', false, null, 2),
  ('riz-coco-mangue', 'sel', 1, 'g', false, null, 3),
  ('riz-coco-mangue', 'mangue', 2, 'piece', false, 'bien mûres', 4),
  ('riz-coco-mangue', 'graine-sesame', 5, 'g', false, 'grillées', 5),
  ('tajine-agneau-petits-pois-artichauts', 'agneau', 650, 'g', false, 'épaule ou collier, en morceaux', 0),
  ('tajine-agneau-petits-pois-artichauts', 'oignon', 2, 'piece', false, null, 1),
  ('tajine-agneau-petits-pois-artichauts', 'ail', 3, 'piece', false, null, 2),
  ('tajine-agneau-petits-pois-artichauts', 'gingembre', 15, 'g', false, null, 3),
  ('tajine-agneau-petits-pois-artichauts', 'curcuma', 2, 'g', false, null, 4),
  ('tajine-agneau-petits-pois-artichauts', 'poivre', 1, 'g', false, null, 5),
  ('tajine-agneau-petits-pois-artichauts', 'huile-olive', 2, 'tbsp', false, null, 6),
  ('tajine-agneau-petits-pois-artichauts', 'eau', 500, 'ml', false, null, 7),
  ('tajine-agneau-petits-pois-artichauts', 'artichaut', 4, 'piece', false, 'fonds', 8),
  ('tajine-agneau-petits-pois-artichauts', 'petit-pois', 400, 'g', false, 'surgelés', 9),
  ('tajine-agneau-petits-pois-artichauts', 'citron-confit', 60, 'g', false, 'un citron', 10),
  ('tajine-agneau-petits-pois-artichauts', 'olive', 60, 'g', false, 'violettes', 11),
  ('tajine-agneau-petits-pois-artichauts', 'coriandre', 20, 'g', false, null, 12),
  ('tajine-agneau-petits-pois-artichauts', 'pain', 300, 'g', false, null, 13),
  ('tibs-boeuf-saute-ethiopien', 'boeuf-rumsteck', 600, 'g', false, 'en cubes', 0),
  ('tibs-boeuf-saute-ethiopien', 'oignon', 2, 'piece', false, null, 1),
  ('tibs-boeuf-saute-ethiopien', 'tomate', 2, 'piece', false, null, 2),
  ('tibs-boeuf-saute-ethiopien', 'poivron', 1, 'piece', false, null, 3),
  ('tibs-boeuf-saute-ethiopien', 'ail', 3, 'piece', false, null, 4),
  ('tibs-boeuf-saute-ethiopien', 'gingembre', 15, 'g', false, null, 5),
  ('tibs-boeuf-saute-ethiopien', 'berbere', 8, 'g', false, null, 6),
  ('tibs-boeuf-saute-ethiopien', 'cumin', 1, 'g', false, null, 7),
  ('tibs-boeuf-saute-ethiopien', 'beurre', 40, 'g', false, null, 8),
  ('tibs-boeuf-saute-ethiopien', 'huile-tournesol', 1, 'tbsp', false, null, 9),
  ('tibs-boeuf-saute-ethiopien', 'thym', 1, 'g', false, null, 10),
  ('tibs-boeuf-saute-ethiopien', 'riz', 300, 'g', false, null, 11)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe and r.household_id is null
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('aji-de-gallina-poulet-creme-noix', 1, 'Pocher le poulet 15 minutes dans l''eau frémissante salée, puis l''effilocher en gardant le bouillon ; tremper le pain dans le lait.'),
  ('aji-de-gallina-poulet-creme-noix', 2, 'Cuire les œufs 10 minutes, les pommes de terre 20 minutes à l''eau, et le riz.'),
  ('aji-de-gallina-poulet-creme-noix', 3, 'Faire fondre les oignons et l''ail hachés dans l''huile, 10 minutes, puis ajouter la pâte d''ají amarillo et cuire 2 minutes.'),
  ('aji-de-gallina-poulet-creme-noix', 4, 'Mixer le pain et le lait avec les noix, ajouter dans la poêle avec une louche de bouillon et cuire 5 minutes en remuant, jusqu''à une crème épaisse.'),
  ('aji-de-gallina-poulet-creme-noix', 5, 'Ajouter le poulet et le parmesan, chauffer 3 minutes et servir avec le riz, les pommes de terre en rondelles, les œufs et les olives.'),
  ('ananas-roti-vanille-sucre-roux', 1, 'Préchauffer le four à 200 °C ; éplucher l''ananas en retirant les yeux et le poser dans un plat.'),
  ('ananas-roti-vanille-sucre-roux', 2, 'Faire fondre le beurre avec le sucre roux, la vanille et la cannelle, 2 minutes, jusqu''à un caramel léger.'),
  ('ananas-roti-vanille-sucre-roux', 3, 'Arroser l''ananas de caramel et rôtir 40 minutes, en l''arrosant toutes les 10 minutes, jusqu''à ce qu''il soit doré et tendre.'),
  ('ananas-roti-vanille-sucre-roux', 4, 'Griller la noix de coco à sec, 2 minutes, jusqu''à ce qu''elle blondisse.'),
  ('ananas-roti-vanille-sucre-roux', 5, 'Chauffer le rhum 1 minute dans une petite casserole, le verser sur l''ananas chaud et l''enflammer à bonne distance, puis couper en tranches, arroser du jus de cuisson et parsemer de coco.'),
  ('ayam-bakar-poulet-grille-soja-sucre', 1, 'Mixer l''ail, les échalotes, le gingembre et le curcuma, et faire mijoter le poulet avec cette pâte et l''eau, 30 minutes à couvert.'),
  ('ayam-bakar-poulet-grille-soja-sucre', 2, 'Mélanger le kecap manis avec un peu de jus de cuisson, jusqu''à une laque sirupeuse.'),
  ('ayam-bakar-poulet-grille-soja-sucre', 3, 'Préchauffer le four en position gril, badigeonner le poulet de kecap manis et le griller 20 minutes, en le badigeonnant à nouveau à mi-cuisson, jusqu''à ce qu''il soit laqué.'),
  ('ayam-bakar-poulet-grille-soja-sucre', 4, 'Cuire le riz et les haricots verts ; mélanger le piment avec le jus de citron vert et un peu de jus de cuisson.'),
  ('ayam-bakar-poulet-grille-soja-sucre', 5, 'Servir le poulet parsemé de coriandre avec le riz, les haricots et la sauce pimentée.'),
  ('bobo-crevettes-manioc-coco', 1, 'Mariner les crevettes avec le jus de citron vert, un peu d''ail et du sel.'),
  ('bobo-crevettes-manioc-coco', 2, 'Cuire le manioc épluché en morceaux 25 minutes à l''eau, puis le mixer avec le lait de coco en crème lisse.'),
  ('bobo-crevettes-manioc-coco', 3, 'Cuire le riz ; faire revenir l''oignon, le reste de l''ail, le poivron et les tomates en dés dans l''huile de palme, 8 minutes.'),
  ('bobo-crevettes-manioc-coco', 4, 'Ajouter les crevettes et cuire 3 minutes, jusqu''à ce qu''elles soient roses.'),
  ('bobo-crevettes-manioc-coco', 5, 'Verser la crème de manioc, chauffer 3 minutes en remuant, ajouter la coriandre et servir avec le riz.'),
  ('boulettes-suedoises-sauce-creme-puree', 1, 'Mélanger la chapelure avec un peu de lait, puis ajouter les viandes, l''œuf, l''oignon râpé, le sel et le poivre, et former des boulettes de la taille d''une noix.'),
  ('boulettes-suedoises-sauce-creme-puree', 2, 'Cuire les pommes de terre épluchées 20 minutes à l''eau salée, puis les écraser avec le reste du lait chaud et une noix de beurre.'),
  ('boulettes-suedoises-sauce-creme-puree', 3, 'Dorer les boulettes dans le reste du beurre, 10 minutes à feu moyen en les roulant, jusqu''à ce qu''elles soient cuites à cœur ; les réserver.'),
  ('boulettes-suedoises-sauce-creme-puree', 4, 'Saupoudrer la farine dans la poêle, cuire 1 minute, puis verser l''eau et le bouillon émietté en fouettant.'),
  ('boulettes-suedoises-sauce-creme-puree', 5, 'Ajouter la crème et la sauce soja, laisser épaissir 3 minutes, puis remettre les boulettes 2 minutes dans la sauce.'),
  ('boulettes-suedoises-sauce-creme-puree', 6, 'Servir avec la purée et la confiture d''airelles.'),
  ('com-tam-cote-porc-oeuf', 1, 'Mariner les côtes avec la citronnelle hachée très finement, la moitié de l''ail et les échalotes hachés, le miel, la sauce soja et la moitié du nuoc-mâm, au moins 30 minutes.'),
  ('com-tam-cote-porc-oeuf', 2, 'Cuire le riz selon le paquet.'),
  ('com-tam-cote-porc-oeuf', 3, 'Pour la sauce, mélanger le reste du nuoc-mâm, le sucre, le jus de citron vert, l''eau et le reste de l''ail.'),
  ('com-tam-cote-porc-oeuf', 4, 'Griller les côtes dans une poêle huilée, 5 à 6 minutes de chaque côté, jusqu''à ce qu''elles soient bien caramélisées, puis cuire les œufs au plat dans le reste d''huile.'),
  ('com-tam-cote-porc-oeuf', 5, 'Servir le riz avec une côte, un œuf, le concombre et la tomate en tranches, et la sauce à part.'),
  ('kibbeh-four-boulgour-boeuf-noix', 1, 'Faire tremper le boulgour 15 minutes dans l''eau froide, l''égoutter en le pressant, puis le mixer avec la plus grande partie de l''agneau, un oignon, le cumin, du sel et un peu d''eau glacée, jusqu''à une pâte.'),
  ('kibbeh-four-boulgour-boeuf-noix', 2, 'Faire revenir l''autre oignon haché dans une partie de l''huile, 5 minutes, puis le reste de l''agneau, la cannelle et les pignons, 6 minutes.'),
  ('kibbeh-four-boulgour-boeuf-noix', 3, 'Préchauffer le four à 190 °C ; tasser la moitié de la pâte dans un plat huilé, étaler la farce, puis couvrir du reste de pâte en lissant avec les mains mouillées.'),
  ('kibbeh-four-boulgour-boeuf-noix', 4, 'Quadriller en losanges, arroser du reste d''huile et cuire 30 minutes, jusqu''à ce que le dessus soit bien doré.'),
  ('kibbeh-four-boulgour-boeuf-noix', 5, 'Servir avec le yaourt mélangé au concombre en dés et à la menthe.'),
  ('mhalbi-creme-riz-cannelle', 1, 'Délayer la farine de riz dans un peu de lait froid.'),
  ('mhalbi-creme-riz-cannelle', 2, 'Chauffer le reste du lait avec le sucre jusqu''à frémissement.'),
  ('mhalbi-creme-riz-cannelle', 3, 'Verser la farine délayée en fouettant et cuire 8 minutes à feu doux sans cesser de remuer, jusqu''à ce que la crème nappe la cuillère, puis ajouter l''eau de fleur d''oranger.'),
  ('mhalbi-creme-riz-cannelle', 4, 'Répartir dans des coupelles et laisser refroidir, puis réfrigérer au moins 2 heures, jusqu''à ce qu''elle soit prise.'),
  ('mhalbi-creme-riz-cannelle', 5, 'Griller les amandes à sec 5 minutes, les concasser et en parsemer les crèmes avec la cannelle.'),
  ('poulet-braise-moutarde-sauce-crudites', 1, 'Mixer un oignon avec l''ail, le gingembre, la moutarde, le piment, la moitié du jus de citron, l''huile et du sel, et en enrober les cuisses incisées ; laisser mariner au moins 1 heure.'),
  ('poulet-braise-moutarde-sauce-crudites', 2, 'Préchauffer le four à 210 °C et rôtir le poulet 40 à 45 minutes sur une grille, en le retournant à mi-cuisson, jusqu''à ce que la peau soit croustillante.'),
  ('poulet-braise-moutarde-sauce-crudites', 3, 'Arroser l''attiéké d''un peu d''eau salée, l''égrener et le cuire 10 minutes à la vapeur, jusqu''à ce qu''il soit tendre et chaud.'),
  ('poulet-braise-moutarde-sauce-crudites', 4, 'Couper les tomates, le concombre et l''autre oignon en petits dés, et les assaisonner du reste du jus de citron, du persil et de sel.'),
  ('poulet-braise-moutarde-sauce-crudites', 5, 'Servir le poulet avec l''attiéké et la sauce crudités.'),
  ('riz-coco-mangue', 1, 'Faire tremper le riz gluant au moins 4 heures dans l''eau froide, l''égoutter et le cuire 25 minutes à la vapeur, jusqu''à ce qu''il soit translucide et tendre.'),
  ('riz-coco-mangue', 2, 'Chauffer les trois quarts du lait de coco avec le sucre et le sel, sans bouillir, jusqu''à ce que le sucre fonde.'),
  ('riz-coco-mangue', 3, 'Verser sur le riz chaud, mélanger et laisser absorber 20 minutes à couvert.'),
  ('riz-coco-mangue', 4, 'Épaissir le reste du lait de coco 3 minutes à feu doux avec une pincée de sel.'),
  ('riz-coco-mangue', 5, 'Servir le riz tiède avec la mangue en tranches, nappé de sauce coco et parsemé de sésame.'),
  ('tajine-agneau-petits-pois-artichauts', 1, 'Mélanger l''agneau avec les oignons râpés, l''ail, le gingembre, le curcuma, le poivre, l''huile et du sel, et le faire revenir 10 minutes dans une cocotte.'),
  ('tajine-agneau-petits-pois-artichauts', 2, 'Verser l''eau, couvrir et mijoter 1 heure 15 à feu doux, jusqu''à ce que la viande soit tendre.'),
  ('tajine-agneau-petits-pois-artichauts', 3, 'Ajouter les fonds d''artichauts coupés en quartiers et cuire 15 minutes.'),
  ('tajine-agneau-petits-pois-artichauts', 4, 'Ajouter les petits pois, les olives et l''écorce du citron confit en lanières, et cuire 10 minutes, jusqu''à ce que la sauce soit onctueuse.'),
  ('tajine-agneau-petits-pois-artichauts', 5, 'Parsemer de coriandre et servir avec le pain.'),
  ('tibs-boeuf-saute-ethiopien', 1, 'Faire fondre le beurre avec l''ail et le gingembre râpés, le berbéré et le cumin, 2 minutes à feu doux, jusqu''à ce qu''il embaume.'),
  ('tibs-boeuf-saute-ethiopien', 2, 'Saisir le bœuf dans l''huile à feu très vif, 3 minutes, jusqu''à ce qu''il soit doré.'),
  ('tibs-boeuf-saute-ethiopien', 3, 'Ajouter les oignons et le poivron émincés et le thym, et sauter 5 minutes.'),
  ('tibs-boeuf-saute-ethiopien', 4, 'Ajouter les tomates en dés et le beurre épicé, et cuire 4 minutes, jusqu''à ce que la sauce enrobe la viande ; cuire le riz.'),
  ('tibs-boeuf-saute-ethiopien', 5, 'Servir aussitôt avec le riz.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe and r.household_id is null;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.household_id is null and r.slug in ('aji-de-gallina-poulet-creme-noix', 'ananas-roti-vanille-sucre-roux', 'ayam-bakar-poulet-grille-soja-sucre', 'bobo-crevettes-manioc-coco', 'boulettes-suedoises-sauce-creme-puree', 'com-tam-cote-porc-oeuf', 'kibbeh-four-boulgour-boeuf-noix', 'mhalbi-creme-riz-cannelle', 'poulet-braise-moutarde-sauce-crudites', 'riz-coco-mangue', 'tajine-agneau-petits-pois-artichauts', 'tibs-boeuf-saute-ethiopien')) <> 132
    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id
      where r.household_id is null and r.slug in ('aji-de-gallina-poulet-creme-noix', 'ananas-roti-vanille-sucre-roux', 'ayam-bakar-poulet-grille-soja-sucre', 'bobo-crevettes-manioc-coco', 'boulettes-suedoises-sauce-creme-puree', 'com-tam-cote-porc-oeuf', 'kibbeh-four-boulgour-boeuf-noix', 'mhalbi-creme-riz-cannelle', 'poulet-braise-moutarde-sauce-crudites', 'riz-coco-mangue', 'tajine-agneau-petits-pois-artichauts', 'tibs-boeuf-saute-ethiopien')) <> 61 then
    raise exception 'Lignes manquantes dans la correction de recettes.';
  end if;
end;
$$;
