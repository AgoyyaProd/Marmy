-- 0124 — Trente et unième lot de recettes du catalogue (publiées et validées) :
-- petits-déjeuners, boissons du matin et desserts légers, de 3 à 33 g de protéines par part (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot31.py depuis scripts/data/recipes-lot31.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 9 recettes, 62 lignes d'ingrédients, 33 étapes.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('noix-coco-rapee', 'Noix de coco râpée', 'epicerie_sucree', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('noix de coco rapee', 'noix-coco-rapee'),
  ('coco rapee', 'noix-coco-rapee'),
  ('noix de coco', 'noix-coco-rapee')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('noix-coco-rapee')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('noix-coco-rapee', 15007, 'Noix de coco, chair, sèche', 692.0, 6.83, 7.81, 6.93, 66.8, 60.6, 13.7, 0.076)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('gaufres-fromage-blanc-avoine', 'Gaufres moelleuses au fromage blanc et flocons d''avoine', 'Des gaufres légères à base d''œufs, de fromage blanc et de flocons d''avoine mixés, parfumées à la vanille. Dorées en quelques minutes au gaufrier, à garnir de fruits frais et d''un peu de miel.', 'Se gardent 2 jours au réfrigérateur ou 1 mois au congélateur ; 2 minutes au grille-pain.', 2, 6, 10, array['petit-dejeuner', 'express']::text[]),
  ('oeufs-brouilles-feta-tomates-poivron', 'Œufs brouillés à la feta, tomates et poivron', 'Inspirés du menemen turc : un poivron et des tomates fondus à la poêle, des œufs brouillés doucement dedans et de la feta émiettée à la fin. À saucer avec du pain grillé.', 'À manger tout de suite : les œufs brouillés sèchent en refroidissant.', 2, 6, 9, array['petit-dejeuner', 'sale', 'poele', 'monde', 'express']::text[]),
  ('sandwich-poulet-fromage-frais-crudites', 'Sandwich complet au poulet, fromage frais et crudités', 'Du pain complet grillé, un fromage frais relevé au citron et à la ciboulette, du poulet cuit, de la salade et du concombre. Un petit-déjeuner salé copieux, ou un en-cas à emporter.', 'Se prépare la veille : 1 jour au réfrigérateur, bien emballé.', 2, 8, 2, array['petit-dejeuner', 'sale', 'express', 'lunch-box']::text[]),
  ('rochers-coco-fromage-blanc', 'Rochers coco au fromage blanc et au miel', 'Des petits rochers à la noix de coco râpée liés au fromage blanc et à l''œuf, sucrés au miel, dorés dehors et moelleux dedans. Très simples, avec quatre ingrédients principaux.', 'Se gardent 3 jours au réfrigérateur dans une boîte fermée.', 8, 10, 15, array['dessert', 'four', 'economique']::text[]),
  ('glace-minute-framboise-fromage-blanc', 'Glace minute à la framboise et au fromage blanc', 'Des framboises surgelées mixées avec du fromage blanc et un peu de miel : une glace onctueuse prête en cinq minutes, sans sorbetière.', 'À manger tout de suite : elle durcit en bloc au congélateur.', 2, 5, 0, array['dessert', 'sans-cuisson', 'express']::text[]),
  ('milkshake-banane-cacahuete', 'Milkshake banane et beurre de cacahuète', 'Une banane bien mûre, du lait, du fromage blanc et une cuillerée de beurre de cacahuète, mixés bien frais. Un petit-déjeuner à boire, rassasiant.', 'Se garde 12 heures au réfrigérateur dans une bouteille fermée ; secouer avant de boire.', 2, 5, 0, array['petit-dejeuner', 'sans-cuisson', 'express']::text[]),
  ('smoothie-myrtilles-chia-cannelle', 'Smoothie myrtilles, chia et cannelle', 'Des myrtilles, du fromage blanc, du lait et des graines de chia qui épaississent le tout, avec une pointe de cannelle. Violet, frais et rassasiant.', 'Se garde 12 heures au réfrigérateur dans une bouteille fermée ; secouer avant de boire.', 2, 5, 0, array['petit-dejeuner', 'sans-cuisson', 'express']::text[]),
  ('smoothie-pomme-cannelle-vanille', 'Smoothie pomme, cannelle et vanille', 'Une pomme croquante mixée avec du fromage blanc, du lait, de la cannelle et de la vanille : le goût d''une tarte aux pommes, en verre.', 'Se garde 12 heures au réfrigérateur dans une bouteille fermée ; secouer avant de boire.', 2, 5, 0, array['petit-dejeuner', 'sans-cuisson', 'express', 'economique']::text[]),
  ('chocolat-chaud-cacao-maison', 'Chocolat chaud maison au cacao, chaud ou glacé', 'Du lait chauffé doucement avec du cacao non sucré, un peu de sucre et de la cannelle, fouetté jusqu''à ce qu''il mousse. Se boit aussi froid, secoué avec des glaçons.', 'Se garde 24 heures au réfrigérateur ; réchauffer doucement ou boire froid.', 2, 3, 5, array['petit-dejeuner', 'express', 'economique']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('gaufres-fromage-blanc-avoine', 'oeuf', 3, 'piece', false, null, 0),
  ('gaufres-fromage-blanc-avoine', 'fromage-blanc', 150, 'g', false, null, 1),
  ('gaufres-fromage-blanc-avoine', 'flocon-avoine', 70, 'g', false, 'mixés en farine', 2),
  ('gaufres-fromage-blanc-avoine', 'levure-chimique', 4, 'g', false, null, 3),
  ('gaufres-fromage-blanc-avoine', 'extrait-vanille', 1, 'tsp', false, null, 4),
  ('gaufres-fromage-blanc-avoine', 'lait', 2, 'tbsp', true, null, 5),
  ('gaufres-fromage-blanc-avoine', 'huile-tournesol', 1, 'tsp', false, 'pour le gaufrier', 6),
  ('gaufres-fromage-blanc-avoine', 'fraise', 150, 'g', true, null, 7),
  ('gaufres-fromage-blanc-avoine', 'miel', 15, 'g', true, null, 8),
  ('oeufs-brouilles-feta-tomates-poivron', 'oeuf', 4, 'piece', false, null, 0),
  ('oeufs-brouilles-feta-tomates-poivron', 'feta', 60, 'g', false, null, 1),
  ('oeufs-brouilles-feta-tomates-poivron', 'tomate', 2, 'piece', false, null, 2),
  ('oeufs-brouilles-feta-tomates-poivron', 'poivron', 0.5, 'piece', false, null, 3),
  ('oeufs-brouilles-feta-tomates-poivron', 'pain', 80, 'g', false, '2 tranches', 4),
  ('oeufs-brouilles-feta-tomates-poivron', 'huile-olive', 1, 'tbsp', false, null, 5),
  ('oeufs-brouilles-feta-tomates-poivron', 'herbes-provence', null, null, true, null, 6),
  ('oeufs-brouilles-feta-tomates-poivron', 'piment', null, null, true, null, 7),
  ('oeufs-brouilles-feta-tomates-poivron', 'poivre', null, null, true, null, 8),
  ('sandwich-poulet-fromage-frais-crudites', 'pain', 140, 'g', false, '4 tranches de pain complet', 0),
  ('sandwich-poulet-fromage-frais-crudites', 'poulet-cuit', 160, 'g', false, 'en tranches', 1),
  ('sandwich-poulet-fromage-frais-crudites', 'fromage-frais', 80, 'g', false, null, 2),
  ('sandwich-poulet-fromage-frais-crudites', 'concombre', 0.5, 'piece', false, null, 3),
  ('sandwich-poulet-fromage-frais-crudites', 'salade', 0.25, 'piece', false, 'quelques feuilles', 4),
  ('sandwich-poulet-fromage-frais-crudites', 'jus-citron', 1, 'tsp', false, null, 5),
  ('sandwich-poulet-fromage-frais-crudites', 'ciboulette', 5, 'g', false, null, 6),
  ('sandwich-poulet-fromage-frais-crudites', 'paprika', null, null, true, null, 7),
  ('sandwich-poulet-fromage-frais-crudites', 'poivre', null, null, true, null, 8),
  ('rochers-coco-fromage-blanc', 'noix-coco-rapee', 100, 'g', false, null, 0),
  ('rochers-coco-fromage-blanc', 'fromage-blanc', 120, 'g', false, null, 1),
  ('rochers-coco-fromage-blanc', 'oeuf', 1, 'piece', false, null, 2),
  ('rochers-coco-fromage-blanc', 'miel', 30, 'g', false, null, 3),
  ('rochers-coco-fromage-blanc', 'fecule-mais', 10, 'g', false, null, 4),
  ('rochers-coco-fromage-blanc', 'extrait-vanille', 1, 'tsp', true, null, 5),
  ('glace-minute-framboise-fromage-blanc', 'framboise', 250, 'g', false, 'surgelées', 0),
  ('glace-minute-framboise-fromage-blanc', 'fromage-blanc', 150, 'g', false, null, 1),
  ('glace-minute-framboise-fromage-blanc', 'miel', 20, 'g', false, null, 2),
  ('glace-minute-framboise-fromage-blanc', 'lait', 2, 'tbsp', true, null, 3),
  ('glace-minute-framboise-fromage-blanc', 'menthe', null, null, true, null, 4),
  ('milkshake-banane-cacahuete', 'banane', 2, 'piece', false, 'bien mûres', 0),
  ('milkshake-banane-cacahuete', 'lait', 350, 'ml', false, null, 1),
  ('milkshake-banane-cacahuete', 'fromage-blanc', 150, 'g', false, null, 2),
  ('milkshake-banane-cacahuete', 'beurre-cacahuete', 25, 'g', false, null, 3),
  ('milkshake-banane-cacahuete', 'extrait-vanille', 0.5, 'tsp', true, null, 4),
  ('milkshake-banane-cacahuete', 'cacao', 5, 'g', true, null, 5),
  ('smoothie-myrtilles-chia-cannelle', 'myrtille', 160, 'g', false, 'fraîches ou surgelées', 0),
  ('smoothie-myrtilles-chia-cannelle', 'fromage-blanc', 150, 'g', false, null, 1),
  ('smoothie-myrtilles-chia-cannelle', 'lait', 250, 'ml', false, null, 2),
  ('smoothie-myrtilles-chia-cannelle', 'graine-chia', 10, 'g', false, null, 3),
  ('smoothie-myrtilles-chia-cannelle', 'cannelle', 1, 'g', false, null, 4),
  ('smoothie-myrtilles-chia-cannelle', 'miel', 15, 'g', true, null, 5),
  ('smoothie-pomme-cannelle-vanille', 'pomme', 2, 'piece', false, null, 0),
  ('smoothie-pomme-cannelle-vanille', 'fromage-blanc', 150, 'g', false, null, 1),
  ('smoothie-pomme-cannelle-vanille', 'lait', 250, 'ml', false, null, 2),
  ('smoothie-pomme-cannelle-vanille', 'cannelle', 2, 'g', false, null, 3),
  ('smoothie-pomme-cannelle-vanille', 'extrait-vanille', 1, 'tsp', false, null, 4),
  ('smoothie-pomme-cannelle-vanille', 'sirop-erable', 1, 'tbsp', true, null, 5),
  ('smoothie-pomme-cannelle-vanille', 'flocon-avoine', 20, 'g', true, null, 6),
  ('chocolat-chaud-cacao-maison', 'lait', 500, 'ml', false, null, 0),
  ('chocolat-chaud-cacao-maison', 'cacao', 20, 'g', false, 'non sucré', 1),
  ('chocolat-chaud-cacao-maison', 'sucre', 20, 'g', false, null, 2),
  ('chocolat-chaud-cacao-maison', 'cannelle', null, null, true, null, 3),
  ('chocolat-chaud-cacao-maison', 'extrait-vanille', 0.5, 'tsp', true, null, 4)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('gaufres-fromage-blanc-avoine', 1, 'Mixer les flocons d''avoine en farine fine.'),
  ('gaufres-fromage-blanc-avoine', 2, 'Fouetter les œufs, le fromage blanc et la vanille, puis incorporer la farine d''avoine et la levure ; détendre avec un peu de lait si la pâte est trop épaisse.'),
  ('gaufres-fromage-blanc-avoine', 3, 'Chauffer le gaufrier et le huiler légèrement au pinceau.'),
  ('gaufres-fromage-blanc-avoine', 4, 'Verser la pâte et cuire 3 à 4 minutes par fournée, jusqu''à ce que les gaufres soient dorées et se détachent toutes seules.'),
  ('gaufres-fromage-blanc-avoine', 5, 'Servir avec les fraises coupées et un filet de miel.'),
  ('oeufs-brouilles-feta-tomates-poivron', 1, 'Faire revenir le poivron en petits dés dans l''huile, 3 minutes à feu moyen, puis ajouter les tomates en dés et cuire 3 minutes, jusqu''à ce que leur eau s''évapore.'),
  ('oeufs-brouilles-feta-tomates-poivron', 2, 'Baisser le feu, verser les œufs battus et remuer doucement 2 à 3 minutes, jusqu''à ce qu''ils soient pris mais encore crémeux.'),
  ('oeufs-brouilles-feta-tomates-poivron', 3, 'Retirer du feu, ajouter la feta émiettée, les herbes, le piment et le poivre.'),
  ('oeufs-brouilles-feta-tomates-poivron', 4, 'Servir aussitôt avec le pain grillé.'),
  ('sandwich-poulet-fromage-frais-crudites', 1, 'Griller légèrement le pain.'),
  ('sandwich-poulet-fromage-frais-crudites', 2, 'Mélanger le fromage frais avec le jus de citron, la ciboulette ciselée, le paprika et le poivre.'),
  ('sandwich-poulet-fromage-frais-crudites', 3, 'Tartiner chaque tranche de fromage frais.'),
  ('sandwich-poulet-fromage-frais-crudites', 4, 'Garnir de salade, de poulet et de concombre en fines rondelles, puis refermer et couper en deux.'),
  ('rochers-coco-fromage-blanc', 1, 'Préchauffer le four à 180 °C et couvrir une plaque de papier cuisson.'),
  ('rochers-coco-fromage-blanc', 2, 'Mélanger le fromage blanc, l''œuf, le miel et la vanille.'),
  ('rochers-coco-fromage-blanc', 3, 'Ajouter la noix de coco et la fécule, et mélanger jusqu''à une pâte qui se tient.'),
  ('rochers-coco-fromage-blanc', 4, 'Former huit petits dômes avec deux cuillères sur la plaque.'),
  ('rochers-coco-fromage-blanc', 5, 'Cuire 12 à 15 minutes, jusqu''à ce que les pointes soient dorées, puis laisser refroidir 10 minutes pour qu''ils se raffermissent.'),
  ('glace-minute-framboise-fromage-blanc', 1, 'Laisser les framboises 2 minutes à température ambiante pour que le mixeur ne force pas.'),
  ('glace-minute-framboise-fromage-blanc', 2, 'Mixer les framboises, le fromage blanc et le miel par à-coups, en raclant les bords entre chaque, jusqu''à une texture lisse ; ajouter un peu de lait si le mélange bloque.'),
  ('glace-minute-framboise-fromage-blanc', 3, 'Servir aussitôt avec un peu de menthe, ou passer 20 minutes au congélateur pour une texture de boule.'),
  ('milkshake-banane-cacahuete', 1, 'Couper les bananes en rondelles ; les passer quelques minutes au congélateur pour un milkshake plus épais.'),
  ('milkshake-banane-cacahuete', 2, 'Verser le lait dans le blender, puis ajouter le fromage blanc, le beurre de cacahuète, la vanille et les bananes.'),
  ('milkshake-banane-cacahuete', 3, 'Mixer 40 à 60 secondes, jusqu''à ce que ce soit lisse et mousseux, et servir aussitôt.'),
  ('smoothie-myrtilles-chia-cannelle', 1, 'Verser le lait dans le blender avec les graines de chia et laisser gonfler 2 minutes.'),
  ('smoothie-myrtilles-chia-cannelle', 2, 'Ajouter les myrtilles, le fromage blanc, la cannelle et le miel.'),
  ('smoothie-myrtilles-chia-cannelle', 3, 'Mixer 30 à 60 secondes, jusqu''à ce que ce soit bien lisse, et servir frais.'),
  ('smoothie-pomme-cannelle-vanille', 1, 'Laver les pommes, retirer le cœur et les couper en morceaux sans les éplucher.'),
  ('smoothie-pomme-cannelle-vanille', 2, 'Verser le lait dans le blender, puis ajouter les pommes, le fromage blanc, la cannelle, la vanille et, si on veut, les flocons et le sirop d''érable.'),
  ('smoothie-pomme-cannelle-vanille', 3, 'Mixer 45 à 60 secondes, jusqu''à ce que ce soit lisse, et servir frais.'),
  ('chocolat-chaud-cacao-maison', 1, 'Fouetter le cacao et le sucre avec un fond de lait froid jusqu''à une pâte sans grumeaux.'),
  ('chocolat-chaud-cacao-maison', 2, 'Ajouter le reste du lait et chauffer 4 à 5 minutes à feu doux en fouettant, sans laisser bouillir, jusqu''à ce qu''il fume et mousse.'),
  ('chocolat-chaud-cacao-maison', 3, 'Parfumer de cannelle ou de vanille et servir ; pour une version glacée, laisser refroidir et secouer avec des glaçons.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('gaufres-fromage-blanc-avoine', 'oeufs-brouilles-feta-tomates-poivron', 'sandwich-poulet-fromage-frais-crudites', 'rochers-coco-fromage-blanc', 'glace-minute-framboise-fromage-blanc', 'milkshake-banane-cacahuete', 'smoothie-myrtilles-chia-cannelle', 'smoothie-pomme-cannelle-vanille', 'chocolat-chaud-cacao-maison')) <> 62 then
    raise exception 'Lignes d''ingrédients manquantes dans le trente et unième lot de recettes.';
  end if;
end;
$$;
