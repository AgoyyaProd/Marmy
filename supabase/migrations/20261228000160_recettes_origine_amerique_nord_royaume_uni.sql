-- 0160 — Recettes remises dans leur version d'origine : Amérique du Nord, Royaume-Uni, Irlande et Suède.
-- Fichier GÉNÉRÉ par scripts/generate-recipes-fix5.py depuis scripts/data/recipes-fix5.py.
-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite
-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.
-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.
-- 13 recettes, 146 lignes d'ingrédients, 65 étapes, 10 nouveaux ingrédients.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('porc-demi-sel', 'Porc demi-sel', 'viandes', 'mass', null, null),
  ('orge-perle', 'Orge perlé', 'feculents', 'mass', null, null),
  ('chilisas', 'Sauce chili suédoise (chilisås)', 'condiments', 'mass', null, null),
  ('andouille-cajun', 'Andouille cajun (saucisse fumée)', 'viandes', 'mass', null, null),
  ('haddock', 'Haddock fumé', 'poissons', 'mass', null, null),
  ('biscuit-graham', 'Biscuits Graham', 'epicerie_sucree', 'mass', null, null),
  ('provolone', 'Provolone', 'fromages', 'mass', null, null),
  ('babeurre', 'Babeurre (lait ribot)', 'oeufs_laitiers', 'volume', 1.036, null),
  ('sauce-piquante', 'Sauce piquante au piment de Cayenne', 'condiments', 'mass', null, null),
  ('grits', 'Grits (maïs concassé)', 'feculents', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('porc demi sel', 'porc-demi-sel'),
  ('petit sale', 'porc-demi-sel'),
  ('palette demi sel', 'porc-demi-sel'),
  ('poitrine demi sel', 'porc-demi-sel'),
  ('bacon joint', 'porc-demi-sel'),
  ('orge perle', 'orge-perle'),
  ('orge perlee', 'orge-perle'),
  ('orge mondee', 'orge-perle'),
  ('orge', 'orge-perle'),
  ('chilisas', 'chilisas'),
  ('chilisås', 'chilisas'),
  ('sauce chili suedoise', 'chilisas'),
  ('andouille cajun', 'andouille-cajun'),
  ('andouille de louisiane', 'andouille-cajun'),
  ('andouille sausage', 'andouille-cajun'),
  ('saucisse andouille', 'andouille-cajun'),
  ('haddock', 'haddock'),
  ('haddock fume', 'haddock'),
  ('eglefin fume', 'haddock'),
  ('filet de haddock', 'haddock'),
  ('biscuits graham', 'biscuit-graham'),
  ('graham crackers', 'biscuit-graham'),
  ('biscuit graham', 'biscuit-graham'),
  ('graham', 'biscuit-graham'),
  ('provolone', 'provolone'),
  ('provola', 'provolone'),
  ('babeurre', 'babeurre'),
  ('lait ribot', 'babeurre'),
  ('lait battu', 'babeurre'),
  ('buttermilk', 'babeurre'),
  ('lait fermente', 'babeurre'),
  ('sauce piquante', 'sauce-piquante'),
  ('hot sauce', 'sauce-piquante'),
  ('sauce au piment de cayenne', 'sauce-piquante'),
  ('red hot', 'sauce-piquante'),
  ('grits', 'grits'),
  ('corn grits', 'grits'),
  ('mais concasse', 'grits'),
  ('hominy grits', 'grits')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)
select i.id, v.diet from (values
  ('porc-demi-sel', 'vegetarian'),
  ('porc-demi-sel', 'vegan'),
  ('porc-demi-sel', 'pescetarian'),
  ('porc-demi-sel', 'no_pork'),
  ('andouille-cajun', 'vegetarian'),
  ('andouille-cajun', 'vegan'),
  ('andouille-cajun', 'pescetarian'),
  ('andouille-cajun', 'no_pork'),
  ('haddock', 'vegetarian'),
  ('haddock', 'vegan'),
  ('provolone', 'vegan'),
  ('babeurre', 'vegan')
) as v(slug, diet) join public.ingredients i on i.slug = v.slug;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.allergen from (values
  ('orge-perle', 'gluten'),
  ('haddock', 'fish'),
  ('biscuit-graham', 'gluten'),
  ('provolone', 'milk'),
  ('babeurre', 'milk')
) as v(slug, allergen) join public.ingredients i on i.slug = v.slug;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('porc-demi-sel'),
  ('orge-perle'),
  ('chilisas'),
  ('andouille-cajun'),
  ('haddock'),
  ('biscuit-graham'),
  ('provolone'),
  ('babeurre'),
  ('sauce-piquante'),
  ('grits')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('porc-demi-sel', 28550, 'Poitrine de porc demi-sel', 270.0, 16.8, 1.3, 0.6, 22.0, 8.3, 0.0, 2.0),
  ('orge-perle', 9321, 'Orge perlée, crue', 346.0, 9.91, 68.6, 0.8, 1.16, 0.24, 9.1, 0.023),
  ('haddock', 26090, 'Haddock (fumé) ou églefin fumé', 97.0, 22.6, 0.0, 0.0, 0.73, 0.17, 0.0, 1.91),
  ('provolone', 12716, 'Provolone', 340.0, 25.6, 0.0, 0.0, 26.6, 17.1, 0.0, 2.19),
  ('babeurre', 19801, 'Lait fermenté à boire ou lait ribot, nature, maigre', 36.2, 3.33, 3.87, 3.87, 0.54, 0.34, 0.05, 0.11)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

-- Absents de Ciqual : médiane des produits référencés sur Open Food Facts (ODbL), pour 100 g.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('chilisas', 82.0, 1.6, 14.0, 11.0, 0.0, 0.0, null, 2.06, 'Médiane de 5 chilisås référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres non renseignées.'),
  ('andouille-cajun', 241.0, 16.47, 2.0, 0.98, 18.18, 6.53, 0.0, 1.8, 'Médiane de 42 saucisses andouille de porc référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sucres sur 39, fibres sur 34.'),
  ('biscuit-graham', 419.35, 6.45, 77.42, 25.81, 10.0, 1.61, 3.23, 1.09, 'Médiane de 37 paquets de graham crackers référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; glucides et fibres sur 36, acides gras saturés sur 35.'),
  ('grits', 351.35, 7.5, 78.4, 0.0, 1.27, 0.0, 3.6, 0.0, 'Médiane de 35 paquets de grits référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; lipides sur 34, sucres, acides gras saturés et fibres sur 31, sel sur 30.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;

update public.recipes r set slug = v.slug, title = v.title, description = v.description,
  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,
  rest_minutes = v.rest, tags = v.tags
from (values
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'bacon-and-cabbage-jambon-chou-sauce-persil', 'Bacon and cabbage, porc demi-sel et chou à l''irlandaise, sauce au persil', 'Le repas de tous les dimanches irlandais : un morceau de porc demi-sel poché longuement, et du chou cuit dans son bouillon, avec des pommes de terre et une sauce blanche au persil.', 'Se garde 3 jours au réfrigérateur.', 4, 15, 100, array['plat', 'mijote', 'monde', 'economique']::text[], 0),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'cobb-salad-poulet-lardons-oeuf-avocat', 'Cobb salad, salade composée au poulet, lardons, œuf, avocat et roquefort', 'La salade inventée au Brown Derby d''Hollywood dans les années 1930 : des rangées bien alignées de poulet grillé, de lardons croustillants, d''œufs durs, d''avocat, de tomates et de roquefort sur un lit de salade, avec une vinaigrette à la moutarde.', 'Les éléments se gardent 2 jours à part ; l''avocat se coupe au moment.', 4, 25, 20, array['plat', 'salade', 'monde', 'lunch-box']::text[], 0),
  ('cock-a-leekie-soupe-poulet-poireaux', 'cock-a-leekie-soupe-poulet-poireaux', 'Cock-a-leekie, soupe écossaise au poulet, aux poireaux et à l''orge', 'La soupe nationale de l''Écosse, servie pour la nuit de Burns : du poulet cuit doucement avec des poireaux en quantité, des carottes et du thym, avec de l''orge perlé pour l''épaissir, puis effiloché dans son bouillon.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur.', 4, 20, 90, array['soupe', 'plat', 'mijote', 'monde']::text[], 0),
  ('flygande-jacob-poulet-banane-cacahuetes', 'flygande-jacob-poulet-banane-cacahuetes', 'Flygande Jacob, gratin suédois de poulet à la crème, banane et cacahuètes', 'Le gratin inventé à Stockholm dans les années 1970, devenu un classique des fêtes de famille : du poulet nappé d''une crème relevée de sauce chili et de curry, avec des bananes et des lardons, gratiné et couvert de cacahuètes grillées. Avec du riz.', 'Se garde 2 jours au réfrigérateur.', 4, 20, 30, array['plat', 'four', 'monde']::text[], 0),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'full-english-breakfast-saucisses-oeufs-haricots', 'Full English breakfast, saucisses, black pudding, œufs, haricots, champignons et tomates', 'Le grand petit-déjeuner anglais des matins de week-end et des cafés de bord de route : des saucisses, du bacon et du black pudding grillés, des œufs au plat, des haricots blancs à la sauce tomate, des champignons et des tomates poêlés, et du pain grillé au beurre.', 'Se mange tout de suite ; les haricots se gardent 3 jours au réfrigérateur.', 4, 15, 25, array['petit-dejeuner', 'sale', 'poele', 'monde']::text[], 0),
  ('gumbo-poulet-saucisse-fumee-gombos', 'gumbo-poulet-saucisse-fumee-gombos', 'Gumbo de Louisiane au poulet, à l''andouille et aux gombos', 'Le ragoût créole de La Nouvelle-Orléans, qui commence par un roux cuit patiemment jusqu''à la couleur du chocolat : du poulet, de l''andouille cajun fumée, la « sainte trinité » oignon-céleri-poivron et des gombos qui épaississent la sauce. Avec du riz.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 25, 75, array['plat', 'mijote', 'monde']::text[], 0),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'kedgeree-riz-cabillaud-fume-oeufs-curry', 'Kedgeree, riz au curry, haddock fumé et œufs durs', 'Le plat anglo-indien des petits-déjeuners victoriens, devenu un repas complet : du riz basmati au curry doux et au beurre, mêlé de haddock fumé poché en flocons, d''œufs durs et de persil, relevé de citron.', 'Se garde 2 jours au réfrigérateur.', 4, 20, 30, array['plat', 'monde']::text[], 0),
  ('key-lime-pie-citron-vert-lait-concentre', 'key-lime-pie-citron-vert-lait-concentre', 'Key lime pie, tarte au citron vert et au lait concentré', 'La tarte des Keys de Floride : un fond croustillant de biscuits Graham au beurre garni d''une crème au citron vert et au lait concentré sucré, qui prend en quelques minutes au four, couverte de crème fouettée.', 'Se garde 3 jours au réfrigérateur.', 8, 20, 25, array['dessert', 'four', 'monde']::text[], 180),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'philly-cheesesteak-boeuf-poivrons-fromage', 'Philly cheesesteak, sandwich au bœuf émincé, oignons, poivrons et fromage fondu', 'Le sandwich de Philadelphie, qu''on commande « wit » ou « witout » oignons : du bœuf tranché très finement, saisi sur la plaque avec des oignons et des poivrons fondants, couvert de provolone qui fond dans la chaleur et glissé dans un long pain.', 'Meilleur tout juste fait.', 4, 20, 20, array['plat', 'poele', 'monde']::text[], 20),
  ('poulet-babeurre-four-mais-coleslaw', 'poulet-babeurre-four-mais-coleslaw', 'Poulet croustillant mariné au babeurre, épis de maïs et coleslaw', 'Le poulet frit des tables du Sud, version au four : des hauts de cuisse marinés dans le babeurre salé et le paprika, qui les rend tendres, puis enrobés de farine épicée et dorés au four, avec du maïs grillé au beurre et un coleslaw.', 'Se garde 2 jours au réfrigérateur ; se recroustille au four.', 4, 25, 40, array['plat', 'four', 'monde']::text[], 120),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'salade-buffalo-poulet-celeri-sauce-yaourt', 'Salade de poulet façon Buffalo, céleri, carottes et sauce au roquefort', 'Les ailes de poulet de Buffalo, dans l''État de New York, transformées en repas : des lanières de poulet rôties et enrobées de sauce piquante au piment de Cayenne et au beurre, sur une salade croquante de céleri, de carottes et de laitue, avec une sauce au yaourt et au roquefort.', 'Le poulet se garde 2 jours au réfrigérateur ; assembler au moment.', 4, 20, 20, array['plat', 'salade', 'monde']::text[], 0),
  ('shrimp-and-grits-crevettes-semoule-mais', 'shrimp-and-grits-crevettes-semoule-mais', 'Shrimp and grits, crevettes aux lardons sur grits au cheddar', 'Le plat de la côte de Caroline du Sud, passé du petit-déjeuner des pêcheurs aux tables des restaurants : des grits, une bouillie de maïs concassé crémeuse au cheddar, couverte de crevettes sautées avec des lardons, de l''ail, du poivron et un trait de citron.', 'Meilleur tout juste fait ; la bouillie durcit au froid.', 4, 15, 35, array['plat', 'poele', 'monde']::text[], 0),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'tourtiere-quebecoise-porc-boeuf-epices', 'Tourtière québécoise au porc et au bœuf épicés', 'La tourte des réveillons du Québec : une farce de porc et de bœuf hachés cuits avec de l''oignon, de la pomme de terre râpée, de la cannelle et du clou de girofle, entre deux pâtes brisées dorées. Avec une salade et des cornichons.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur.', 6, 30, 60, array['plat', 'four', 'monde', 'batch-cooking']::text[], 0)
) as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)
where r.slug = v.old_slug and r.household_id is null;

do $$
begin
  if (select count(*) from public.recipes where slug in ('bacon-and-cabbage-jambon-chou-sauce-persil', 'cobb-salad-poulet-lardons-oeuf-avocat', 'cock-a-leekie-soupe-poulet-poireaux', 'flygande-jacob-poulet-banane-cacahuetes', 'full-english-breakfast-saucisses-oeufs-haricots', 'gumbo-poulet-saucisse-fumee-gombos', 'kedgeree-riz-cabillaud-fume-oeufs-curry', 'key-lime-pie-citron-vert-lait-concentre', 'philly-cheesesteak-boeuf-poivrons-fromage', 'poulet-babeurre-four-mais-coleslaw', 'salade-buffalo-poulet-celeri-sauce-yaourt', 'shrimp-and-grits-crevettes-semoule-mais', 'tourtiere-quebecoise-porc-boeuf-epices') and household_id is null) <> 13 then
    raise exception 'Recette à corriger introuvable.';
  end if;
end;
$$;

delete from public.recipe_ingredients ri using public.recipes r
where r.id = ri.recipe_id and r.household_id is null and r.slug in ('bacon-and-cabbage-jambon-chou-sauce-persil', 'cobb-salad-poulet-lardons-oeuf-avocat', 'cock-a-leekie-soupe-poulet-poireaux', 'flygande-jacob-poulet-banane-cacahuetes', 'full-english-breakfast-saucisses-oeufs-haricots', 'gumbo-poulet-saucisse-fumee-gombos', 'kedgeree-riz-cabillaud-fume-oeufs-curry', 'key-lime-pie-citron-vert-lait-concentre', 'philly-cheesesteak-boeuf-poivrons-fromage', 'poulet-babeurre-four-mais-coleslaw', 'salade-buffalo-poulet-celeri-sauce-yaourt', 'shrimp-and-grits-crevettes-semoule-mais', 'tourtiere-quebecoise-porc-boeuf-epices');

delete from public.recipe_steps st using public.recipes r
where r.id = st.recipe_id and r.household_id is null and r.slug in ('bacon-and-cabbage-jambon-chou-sauce-persil', 'cobb-salad-poulet-lardons-oeuf-avocat', 'cock-a-leekie-soupe-poulet-poireaux', 'flygande-jacob-poulet-banane-cacahuetes', 'full-english-breakfast-saucisses-oeufs-haricots', 'gumbo-poulet-saucisse-fumee-gombos', 'kedgeree-riz-cabillaud-fume-oeufs-curry', 'key-lime-pie-citron-vert-lait-concentre', 'philly-cheesesteak-boeuf-poivrons-fromage', 'poulet-babeurre-four-mais-coleslaw', 'salade-buffalo-poulet-celeri-sauce-yaourt', 'shrimp-and-grits-crevettes-semoule-mais', 'tourtiere-quebecoise-porc-boeuf-epices');

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'porc-demi-sel', 700, 'g', false, 'en un morceau', 0),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'chou-vert', 600, 'g', false, null, 1),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'pomme-de-terre', 800, 'g', false, null, 2),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'bouillon-volaille', 1, 'piece', false, null, 3),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'eau', 2000, 'ml', false, null, 4),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'beurre', 30, 'g', false, null, 5),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'farine', 25, 'g', false, null, 6),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'lait', 400, 'ml', false, null, 7),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'persil', 20, 'g', false, null, 8),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 'moutarde', 1, 'tbsp', false, null, 9),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'poulet-filet', 500, 'g', false, null, 0),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'lardon', 120, 'g', false, null, 1),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'oeuf', 4, 'piece', false, null, 2),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'avocat', 2, 'piece', false, null, 3),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'tomate', 3, 'piece', false, null, 4),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'roquefort', 60, 'g', false, null, 5),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'salade', 2, 'piece', false, null, 6),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'ciboulette', 10, 'g', false, null, 7),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'huile-olive', 4, 'tbsp', false, null, 8),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'vinaigre', 2, 'tbsp', false, null, 9),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'moutarde', 1, 'tbsp', false, null, 10),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 'pain', 150, 'g', false, null, 11),
  ('cock-a-leekie-soupe-poulet-poireaux', 'poulet-cuisse', 4, 'piece', false, null, 0),
  ('cock-a-leekie-soupe-poulet-poireaux', 'poireau', 4, 'piece', false, null, 1),
  ('cock-a-leekie-soupe-poulet-poireaux', 'carotte', 2, 'piece', false, null, 2),
  ('cock-a-leekie-soupe-poulet-poireaux', 'celeri-branche', 100, 'g', false, null, 3),
  ('cock-a-leekie-soupe-poulet-poireaux', 'orge-perle', 80, 'g', false, null, 4),
  ('cock-a-leekie-soupe-poulet-poireaux', 'thym', 2, 'g', false, null, 5),
  ('cock-a-leekie-soupe-poulet-poireaux', 'laurier', 2, 'piece', false, null, 6),
  ('cock-a-leekie-soupe-poulet-poireaux', 'eau', 2000, 'ml', false, null, 7),
  ('cock-a-leekie-soupe-poulet-poireaux', 'bouillon-volaille', 1, 'piece', false, null, 8),
  ('cock-a-leekie-soupe-poulet-poireaux', 'persil', 15, 'g', false, null, 9),
  ('cock-a-leekie-soupe-poulet-poireaux', 'pain', 200, 'g', false, null, 10),
  ('flygande-jacob-poulet-banane-cacahuetes', 'poulet-filet', 600, 'g', false, 'en morceaux', 0),
  ('flygande-jacob-poulet-banane-cacahuetes', 'lardon', 120, 'g', false, null, 1),
  ('flygande-jacob-poulet-banane-cacahuetes', 'creme', 200, 'ml', false, null, 2),
  ('flygande-jacob-poulet-banane-cacahuetes', 'chilisas', 100, 'g', false, null, 3),
  ('flygande-jacob-poulet-banane-cacahuetes', 'curry', 2, 'g', false, null, 4),
  ('flygande-jacob-poulet-banane-cacahuetes', 'banane', 2, 'piece', false, null, 5),
  ('flygande-jacob-poulet-banane-cacahuetes', 'cacahuete', 40, 'g', false, 'grillées, non salées', 6),
  ('flygande-jacob-poulet-banane-cacahuetes', 'riz', 260, 'g', false, null, 7),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'saucisse', 4, 'piece', false, null, 0),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'lardon', 60, 'g', false, null, 1),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'boudin-noir', 120, 'g', false, 'black pudding, en tranches', 2),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'oeuf', 4, 'piece', false, null, 3),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'haricot-blanc', 400, 'g', false, 'égouttés', 4),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'tomate-concassee', 200, 'g', false, null, 5),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'sucre', 5, 'g', false, null, 6),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'champignon', 250, 'g', false, null, 7),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'tomate', 2, 'piece', false, null, 8),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'pain', 160, 'g', false, null, 9),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'beurre', 20, 'g', false, null, 10),
  ('full-english-breakfast-saucisses-oeufs-haricots', 'huile-tournesol', 1, 'tbsp', false, null, 11),
  ('gumbo-poulet-saucisse-fumee-gombos', 'poulet-haut-cuisse', 600, 'g', false, 'désossés', 0),
  ('gumbo-poulet-saucisse-fumee-gombos', 'andouille-cajun', 250, 'g', false, null, 1),
  ('gumbo-poulet-saucisse-fumee-gombos', 'gombo', 250, 'g', false, null, 2),
  ('gumbo-poulet-saucisse-fumee-gombos', 'oignon', 1, 'piece', false, null, 3),
  ('gumbo-poulet-saucisse-fumee-gombos', 'celeri-branche', 150, 'g', false, null, 4),
  ('gumbo-poulet-saucisse-fumee-gombos', 'poivron', 1, 'piece', false, null, 5),
  ('gumbo-poulet-saucisse-fumee-gombos', 'ail', 3, 'piece', false, null, 6),
  ('gumbo-poulet-saucisse-fumee-gombos', 'farine', 45, 'g', false, null, 7),
  ('gumbo-poulet-saucisse-fumee-gombos', 'huile-tournesol', 3, 'tbsp', false, null, 8),
  ('gumbo-poulet-saucisse-fumee-gombos', 'tomate-concassee', 200, 'g', false, null, 9),
  ('gumbo-poulet-saucisse-fumee-gombos', 'paprika', 4, 'g', false, null, 10),
  ('gumbo-poulet-saucisse-fumee-gombos', 'piment', 2, 'g', false, null, 11),
  ('gumbo-poulet-saucisse-fumee-gombos', 'thym', 1, 'g', false, null, 12),
  ('gumbo-poulet-saucisse-fumee-gombos', 'laurier', 2, 'piece', false, null, 13),
  ('gumbo-poulet-saucisse-fumee-gombos', 'bouillon-volaille', 1, 'piece', false, null, 14),
  ('gumbo-poulet-saucisse-fumee-gombos', 'eau', 1000, 'ml', false, null, 15),
  ('gumbo-poulet-saucisse-fumee-gombos', 'riz', 200, 'g', false, null, 16),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'riz-basmati', 280, 'g', false, null, 0),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'haddock', 500, 'g', false, 'fumé', 1),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'oeuf', 4, 'piece', false, null, 2),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'lait', 300, 'ml', false, null, 3),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'oignon', 1, 'piece', false, null, 4),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'curry', 6, 'g', false, null, 5),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'curcuma', 1, 'g', false, null, 6),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'beurre', 40, 'g', false, null, 7),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'persil', 15, 'g', false, null, 8),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'jus-citron', 2, 'tbsp', false, null, 9),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 'laurier', 1, 'piece', false, null, 10),
  ('key-lime-pie-citron-vert-lait-concentre', 'biscuit-graham', 200, 'g', false, null, 0),
  ('key-lime-pie-citron-vert-lait-concentre', 'beurre', 80, 'g', false, 'fondu', 1),
  ('key-lime-pie-citron-vert-lait-concentre', 'sucre', 25, 'g', false, null, 2),
  ('key-lime-pie-citron-vert-lait-concentre', 'oeuf', 3, 'piece', false, 'les jaunes', 3),
  ('key-lime-pie-citron-vert-lait-concentre', 'lait-concentre-sucre', 400, 'g', false, null, 4),
  ('key-lime-pie-citron-vert-lait-concentre', 'jus-citron-vert', 130, 'ml', false, null, 5),
  ('key-lime-pie-citron-vert-lait-concentre', 'creme-liquide', 20, 'cl', false, null, 6),
  ('key-lime-pie-citron-vert-lait-concentre', 'sucre-glace', 20, 'g', false, null, 7),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'boeuf-entrecote', 600, 'g', false, null, 0),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'oignon', 2, 'piece', false, null, 1),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'poivron', 2, 'piece', false, null, 2),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'champignon', 150, 'g', false, null, 3),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'provolone', 140, 'g', false, 'en tranches', 4),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'pain', 320, 'g', false, '4 pains longs', 5),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'huile-tournesol', 2, 'tbsp', false, null, 6),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 'salade', 1, 'piece', false, null, 7),
  ('poulet-babeurre-four-mais-coleslaw', 'poulet-haut-cuisse', 800, 'g', false, null, 0),
  ('poulet-babeurre-four-mais-coleslaw', 'babeurre', 400, 'ml', false, null, 1),
  ('poulet-babeurre-four-mais-coleslaw', 'paprika', 6, 'g', false, null, 2),
  ('poulet-babeurre-four-mais-coleslaw', 'ail', 2, 'piece', false, null, 3),
  ('poulet-babeurre-four-mais-coleslaw', 'farine', 100, 'g', false, null, 4),
  ('poulet-babeurre-four-mais-coleslaw', 'piment', 1, 'g', false, null, 5),
  ('poulet-babeurre-four-mais-coleslaw', 'huile-tournesol', 4, 'tbsp', false, null, 6),
  ('poulet-babeurre-four-mais-coleslaw', 'mais', 400, 'g', false, null, 7),
  ('poulet-babeurre-four-mais-coleslaw', 'beurre', 20, 'g', false, null, 8),
  ('poulet-babeurre-four-mais-coleslaw', 'chou-vert', 300, 'g', false, null, 9),
  ('poulet-babeurre-four-mais-coleslaw', 'carotte', 1, 'piece', false, null, 10),
  ('poulet-babeurre-four-mais-coleslaw', 'mayonnaise', 60, 'g', false, null, 11),
  ('poulet-babeurre-four-mais-coleslaw', 'vinaigre', 1, 'tbsp', false, null, 12),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'poulet-filet', 650, 'g', false, null, 0),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'beurre', 30, 'g', false, null, 1),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'sauce-piquante', 80, 'g', false, 'au piment de Cayenne', 2),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'ail', 1, 'piece', false, null, 3),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'celeri-branche', 200, 'g', false, null, 4),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'carotte', 2, 'piece', false, null, 5),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'salade', 2, 'piece', false, null, 6),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'yaourt', 2, 'piece', false, null, 7),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'roquefort', 40, 'g', false, 'émietté', 8),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 'pain', 150, 'g', false, null, 9),
  ('shrimp-and-grits-crevettes-semoule-mais', 'grits', 200, 'g', false, null, 0),
  ('shrimp-and-grits-crevettes-semoule-mais', 'lait', 500, 'ml', false, null, 1),
  ('shrimp-and-grits-crevettes-semoule-mais', 'eau', 500, 'ml', false, null, 2),
  ('shrimp-and-grits-crevettes-semoule-mais', 'cheddar', 80, 'g', false, 'râpé', 3),
  ('shrimp-and-grits-crevettes-semoule-mais', 'beurre', 20, 'g', false, null, 4),
  ('shrimp-and-grits-crevettes-semoule-mais', 'crevette', 500, 'g', false, 'décortiquées', 5),
  ('shrimp-and-grits-crevettes-semoule-mais', 'lardon', 100, 'g', false, null, 6),
  ('shrimp-and-grits-crevettes-semoule-mais', 'poivron', 1, 'piece', false, null, 7),
  ('shrimp-and-grits-crevettes-semoule-mais', 'ail', 3, 'piece', false, null, 8),
  ('shrimp-and-grits-crevettes-semoule-mais', 'paprika', 3, 'g', false, null, 9),
  ('shrimp-and-grits-crevettes-semoule-mais', 'jus-citron', 2, 'tbsp', false, null, 10),
  ('shrimp-and-grits-crevettes-semoule-mais', 'ciboulette', 10, 'g', false, null, 11),
  ('shrimp-and-grits-crevettes-semoule-mais', 'haricot-vert', 300, 'g', false, null, 12),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'pate-brisee', 2, 'piece', false, null, 0),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'porc', 400, 'g', false, 'haché', 1),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'boeuf-hache', 400, 'g', false, null, 2),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'oignon', 1, 'piece', false, null, 3),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'pomme-de-terre', 250, 'g', false, null, 4),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'ail', 2, 'piece', false, null, 5),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'cannelle', 2, 'g', false, null, 6),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'clou-girofle', 0.5, 'g', false, 'moulu', 7),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'thym', 1, 'g', false, null, 8),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'eau', 200, 'ml', false, null, 9),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'oeuf', 1, 'piece', false, null, 10),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'salade', 1, 'piece', false, null, 11),
  ('tourtiere-quebecoise-porc-boeuf-epices', 'cornichon', 80, 'g', false, null, 12)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe and r.household_id is null
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 1, 'Couvrir le porc d''eau froide, porter à ébullition 2 minutes pour le dessaler, puis jeter l''eau ; le remettre dans l''eau fraîche avec le bouillon et le pocher 1 heure 15 à frémissement.'),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 2, 'Ajouter les pommes de terre et cuire 20 minutes, puis le chou en quartiers, 10 minutes, jusqu''à ce qu''il soit tendre.'),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 3, 'Faire fondre le beurre, ajouter la farine, puis le lait en fouettant, et cuire 5 minutes, jusqu''à une sauce nappante.'),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 4, 'Ajouter le persil haché et une louche de bouillon à la sauce.'),
  ('bacon-and-cabbage-jambon-chou-sauce-persil', 5, 'Servir le porc tranché et le chou égouttés avec les pommes de terre, la sauce et la moutarde.'),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 1, 'Griller le poulet assaisonné à la poêle, 5 minutes de chaque côté, jusqu''à ce qu''il soit cuit à cœur, puis le couper en dés.'),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 2, 'Faire dorer les lardons à sec, 6 minutes, et cuire les œufs 9 minutes, puis les écaler et les couper.'),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 3, 'Fouetter l''huile, le vinaigre, la moutarde, du sel et du poivre.'),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 4, 'Disposer la salade dans un grand plat et poser en rangées le poulet, les lardons, les œufs, l''avocat et les tomates en dés et le roquefort émietté.'),
  ('cobb-salad-poulet-lardons-oeuf-avocat', 5, 'Parsemer de ciboulette, arroser de vinaigrette à table et servir avec le pain.'),
  ('cock-a-leekie-soupe-poulet-poireaux', 1, 'Cuire les cuisses dans l''eau avec le bouillon, le vert des poireaux, le thym et le laurier, 45 minutes à frémissement, en écumant.'),
  ('cock-a-leekie-soupe-poulet-poireaux', 2, 'Retirer le poulet, filtrer le bouillon et effilocher la chair en jetant la peau et les os.'),
  ('cock-a-leekie-soupe-poulet-poireaux', 3, 'Remettre le bouillon à cuire avec le blanc des poireaux en rondelles, les carottes et le céleri en dés et l''orge rincé, 35 minutes, jusqu''à ce qu''il soit tendre.'),
  ('cock-a-leekie-soupe-poulet-poireaux', 4, 'Ajouter le poulet et cuire 5 minutes.'),
  ('cock-a-leekie-soupe-poulet-poireaux', 5, 'Parsemer de persil et servir avec le pain.'),
  ('flygande-jacob-poulet-banane-cacahuetes', 1, 'Préchauffer le four à 200 °C ; faire dorer les lardons à sec, 5 minutes.'),
  ('flygande-jacob-poulet-banane-cacahuetes', 2, 'Saisir le poulet salé dans la graisse des lardons, 4 minutes, et le disposer dans un plat avec les lardons.'),
  ('flygande-jacob-poulet-banane-cacahuetes', 3, 'Fouetter la crème avec la sauce chili et le curry, et la verser sur le poulet.'),
  ('flygande-jacob-poulet-banane-cacahuetes', 4, 'Couvrir de bananes en rondelles et cuire 20 minutes, jusqu''à ce que la sauce bouillonne ; cuire le riz.'),
  ('flygande-jacob-poulet-banane-cacahuetes', 5, 'Parsemer de cacahuètes concassées et servir avec le riz.'),
  ('full-english-breakfast-saucisses-oeufs-haricots', 1, 'Cuire les haricots avec la tomate concassée, le sucre et du sel, 10 minutes à feu doux, jusqu''à une sauce épaisse.'),
  ('full-english-breakfast-saucisses-oeufs-haricots', 2, 'Dorer les saucisses dans l''huile, 12 minutes, en les tournant, puis les lardons et les tranches de black pudding, 4 minutes, et les garder au chaud.'),
  ('full-english-breakfast-saucisses-oeufs-haricots', 3, 'Dans la même poêle, faire sauter les champignons émincés, 5 minutes, et les tomates coupées en deux, 3 minutes côté chair.'),
  ('full-english-breakfast-saucisses-oeufs-haricots', 4, 'Cuire les œufs au plat, 3 minutes, et griller le pain.'),
  ('full-english-breakfast-saucisses-oeufs-haricots', 5, 'Servir le tout ensemble sur de grandes assiettes, avec le pain beurré.'),
  ('gumbo-poulet-saucisse-fumee-gombos', 1, 'Cuire la farine dans l''huile à feu moyen-doux, 20 minutes, en remuant sans cesse, jusqu''à un roux brun foncé.'),
  ('gumbo-poulet-saucisse-fumee-gombos', 2, 'Ajouter l''oignon, le céleri et le poivron en dés et l''ail, et cuire 8 minutes, jusqu''à ce qu''ils soient tendres.'),
  ('gumbo-poulet-saucisse-fumee-gombos', 3, 'Verser l''eau chaude petit à petit en fouettant, puis le bouillon, la tomate, les épices, le thym et le laurier.'),
  ('gumbo-poulet-saucisse-fumee-gombos', 4, 'Ajouter le poulet en morceaux, l''andouille en rondelles et les gombos en tronçons, et mijoter 40 minutes, jusqu''à ce que la sauce soit épaisse ; cuire le riz.'),
  ('gumbo-poulet-saucisse-fumee-gombos', 5, 'Servir le gumbo sur le riz.'),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 1, 'Pocher le haddock dans le lait avec le laurier, 8 minutes à frémissement, puis l''effeuiller en gros flocons.'),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 2, 'Cuire les œufs 9 minutes, les refroidir, les écaler et les couper en quartiers.'),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 3, 'Faire fondre l''oignon haché dans le beurre, 6 minutes, puis le curry et le curcuma, 1 minute, et le riz rincé.'),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 4, 'Couvrir d''eau salée et cuire 12 minutes à couvert, jusqu''à ce que le riz soit tendre, puis y mélanger délicatement le haddock et le jus de citron.'),
  ('kedgeree-riz-cabillaud-fume-oeufs-curry', 5, 'Garnir d''œufs et de persil et servir chaud.'),
  ('key-lime-pie-citron-vert-lait-concentre', 1, 'Préchauffer le four à 180 °C ; écraser les biscuits en fine chapelure et les mélanger avec le beurre fondu et le sucre, jusqu''à ce que le mélange ait la texture du sable mouillé.'),
  ('key-lime-pie-citron-vert-lait-concentre', 2, 'Le tasser au fond et sur les bords d''un moule et cuire 10 minutes, jusqu''à ce qu''il sente le biscuit grillé ; laisser tiédir.'),
  ('key-lime-pie-citron-vert-lait-concentre', 3, 'Fouetter les jaunes avec le lait concentré, puis le jus de citron vert, jusqu''à ce que le mélange épaississe.'),
  ('key-lime-pie-citron-vert-lait-concentre', 4, 'Verser sur le fond et cuire 12 minutes, jusqu''à ce que la crème soit prise mais tremblotante, puis laisser refroidir et garder 3 heures au frais.'),
  ('key-lime-pie-citron-vert-lait-concentre', 5, 'Fouetter la crème avec le sucre glace et l''étaler sur la tarte avant de servir.'),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 1, 'Mettre le bœuf 20 minutes au congélateur, puis le trancher aussi finement que possible.'),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 2, 'Faire fondre les oignons et les poivrons émincés et les champignons dans la moitié de l''huile, 12 minutes, jusqu''à ce qu''ils soient dorés.'),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 3, 'Saisir le bœuf dans le reste d''huile très chaude, 2 minutes, en le hachant à la spatule, et le mêler aux légumes.'),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 4, 'Répartir en quatre tas dans la poêle, couvrir de provolone et laisser fondre 1 minute à couvert.'),
  ('philly-cheesesteak-boeuf-poivrons-fromage', 5, 'Ouvrir les pains, y glisser chaque tas à la spatule et servir avec la salade.'),
  ('poulet-babeurre-four-mais-coleslaw', 1, 'Mariner le poulet dans le babeurre avec la moitié du paprika, l''ail pilé et du sel, au moins 2 heures au frais.'),
  ('poulet-babeurre-four-mais-coleslaw', 2, 'Préchauffer le four à 210 °C ; mélanger la farine avec le reste de paprika, le piment et du sel, et y rouler le poulet égoutté.'),
  ('poulet-babeurre-four-mais-coleslaw', 3, 'Poser le poulet sur une plaque huilée, l''arroser du reste d''huile et cuire 35 à 40 minutes en le retournant, jusqu''à ce qu''il soit doré, croustillant et cuit à cœur.'),
  ('poulet-babeurre-four-mais-coleslaw', 4, 'Émincer le chou, râper la carotte et mélanger avec la mayonnaise et le vinaigre ; faire griller le maïs au beurre à la poêle, 6 minutes.'),
  ('poulet-babeurre-four-mais-coleslaw', 5, 'Servir le poulet avec le maïs et le coleslaw.'),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 1, 'Préchauffer le four à 220 °C ; couper le poulet en lanières, l''assaisonner et le rôtir 15 minutes sur une plaque, jusqu''à ce qu''il soit doré.'),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 2, 'Faire fondre le beurre avec la sauce piquante et l''ail pilé, 1 minute, en fouettant.'),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 3, 'Enrober le poulet chaud de cette sauce.'),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 4, 'Couper le céleri et les carottes en bâtonnets et mélanger les yaourts avec le roquefort, du sel et du poivre.'),
  ('salade-buffalo-poulet-celeri-sauce-yaourt', 5, 'Servir le poulet sur la salade avec les bâtonnets, la sauce et le pain.'),
  ('shrimp-and-grits-crevettes-semoule-mais', 1, 'Porter le lait et l''eau salés à frémissement et y verser les grits en pluie en fouettant.'),
  ('shrimp-and-grits-crevettes-semoule-mais', 2, 'Cuire 25 minutes à feu doux en remuant souvent, jusqu''à une bouillie épaisse et lisse, puis ajouter le cheddar et le beurre.'),
  ('shrimp-and-grits-crevettes-semoule-mais', 3, 'Faire dorer les lardons, 5 minutes, puis le poivron en dés, 4 minutes ; cuire les haricots verts 8 minutes.'),
  ('shrimp-and-grits-crevettes-semoule-mais', 4, 'Ajouter l''ail, le paprika et les crevettes, et cuire 3 minutes, jusqu''à ce qu''elles soient roses, puis le jus de citron.'),
  ('shrimp-and-grits-crevettes-semoule-mais', 5, 'Servir les crevettes sur la bouillie, parsemées de ciboulette, avec les haricots.'),
  ('tourtiere-quebecoise-porc-boeuf-epices', 1, 'Cuire le porc, le bœuf, l''oignon haché, l''ail et les épices avec l''eau, 20 minutes à feu doux, en émiettant, jusqu''à ce que presque tout le liquide se soit évaporé.'),
  ('tourtiere-quebecoise-porc-boeuf-epices', 2, 'Râper la pomme de terre, l''ajouter et cuire 10 minutes, jusqu''à ce que la farce se tienne, puis la laisser tiédir ; préchauffer le four à 200 °C.'),
  ('tourtiere-quebecoise-porc-boeuf-epices', 3, 'Foncer un moule d''une pâte, garnir de farce, couvrir de l''autre pâte et souder les bords.'),
  ('tourtiere-quebecoise-porc-boeuf-epices', 4, 'Dorer à l''œuf battu, faire une cheminée et cuire 30 minutes, jusqu''à ce que la pâte soit bien dorée.'),
  ('tourtiere-quebecoise-porc-boeuf-epices', 5, 'Laisser reposer 10 minutes et servir avec la salade et les cornichons.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe and r.household_id is null;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.household_id is null and r.slug in ('bacon-and-cabbage-jambon-chou-sauce-persil', 'cobb-salad-poulet-lardons-oeuf-avocat', 'cock-a-leekie-soupe-poulet-poireaux', 'flygande-jacob-poulet-banane-cacahuetes', 'full-english-breakfast-saucisses-oeufs-haricots', 'gumbo-poulet-saucisse-fumee-gombos', 'kedgeree-riz-cabillaud-fume-oeufs-curry', 'key-lime-pie-citron-vert-lait-concentre', 'philly-cheesesteak-boeuf-poivrons-fromage', 'poulet-babeurre-four-mais-coleslaw', 'salade-buffalo-poulet-celeri-sauce-yaourt', 'shrimp-and-grits-crevettes-semoule-mais', 'tourtiere-quebecoise-porc-boeuf-epices')) <> 146
    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id
      where r.household_id is null and r.slug in ('bacon-and-cabbage-jambon-chou-sauce-persil', 'cobb-salad-poulet-lardons-oeuf-avocat', 'cock-a-leekie-soupe-poulet-poireaux', 'flygande-jacob-poulet-banane-cacahuetes', 'full-english-breakfast-saucisses-oeufs-haricots', 'gumbo-poulet-saucisse-fumee-gombos', 'kedgeree-riz-cabillaud-fume-oeufs-curry', 'key-lime-pie-citron-vert-lait-concentre', 'philly-cheesesteak-boeuf-poivrons-fromage', 'poulet-babeurre-four-mais-coleslaw', 'salade-buffalo-poulet-celeri-sauce-yaourt', 'shrimp-and-grits-crevettes-semoule-mais', 'tourtiere-quebecoise-porc-boeuf-epices')) <> 65 then
    raise exception 'Lignes manquantes dans la correction de recettes.';
  end if;
end;
$$;
