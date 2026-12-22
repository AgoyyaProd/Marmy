-- 0122 — Vingt-neuvième lot de recettes du catalogue (publiées et validées) :
-- petits-déjeuners salés simples, de 9 à 25 g de protéines par part (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot29.py depuis scripts/data/recipes-lot29.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 12 recettes, 85 lignes d'ingrédients, 46 étapes.

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('pan-con-tomate-jambon-cru', 'Pan con tomate et jambon cru', 'Le petit-déjeuner catalan : du pain grillé frotté à l''ail et à la tomate bien mûre, un filet d''huile d''olive, une pincée de sel et une tranche de jambon cru. Prêt en cinq minutes.', 'À manger tout de suite : le pain ramollit sous la tomate.', 2, 5, 3, array['petit-dejeuner', 'sale', 'monde', 'express']::text[]),
  ('assiette-kahvalti-feta-olives-oeuf', 'Assiette turque du matin : feta, tomate, concombre, olives et œuf dur', 'Le kahvaltı turc en version simple : une assiette à picorer avec de la feta, des tomates, du concombre, des olives, un œuf dur et du pain. Rien à cuisiner sauf l''œuf.', 'Les œufs durs écalés se gardent 3 jours au réfrigérateur : en cuire d''avance pour la semaine.', 2, 6, 9, array['petit-dejeuner', 'sale', 'monde', 'express']::text[]),
  ('tartines-gouda-concombre-tomate', 'Tartines au gouda, concombre et tomate', 'Le petit-déjeuner néerlandais : du pain beurré, de fines tranches de gouda, du concombre et de la tomate, une touche de poivre. Sans cuisson, en cinq minutes.', 'À manger tout de suite ; se prépare aussi la veille, bien emballé, sans la tomate.', 2, 5, 0, array['petit-dejeuner', 'sale', 'sans-cuisson', 'monde', 'express']::text[]),
  ('tartines-fromage-frais-radis-ciboulette', 'Tartines au fromage frais, radis et ciboulette', 'La tartine allemande du matin : du pain de seigle ou complet tartiné de fromage frais, couvert de fines rondelles de radis et de beaucoup de ciboulette. Croquant et frais.', 'À manger tout de suite.', 2, 5, 0, array['petit-dejeuner', 'sale', 'sans-cuisson', 'monde', 'express']::text[]),
  ('molletes-haricots-fromage', 'Molletes : tartines gratinées aux haricots rouges et fromage', 'Le petit-déjeuner mexicain du quotidien : du pain garni de haricots rouges écrasés et de fromage, passé quelques minutes sous le gril, servi avec une tomate en dés et de la coriandre.', 'Les haricots écrasés se gardent 3 jours au réfrigérateur ; gratiner au moment.', 2, 5, 6, array['petit-dejeuner', 'sale', 'four', 'monde', 'express', 'economique']::text[]),
  ('quesadilla-oeuf-fromage', 'Quesadilla du matin à l''œuf et au fromage', 'Une tortilla garnie d''œuf battu et de fromage, cuite à la poêle puis pliée en deux : croustillante dehors, fondante dedans. Un petit-déjeuner mexicain en dix minutes.', 'À manger tout de suite, ou à emporter enveloppé dans du papier aluminium.', 2, 4, 6, array['petit-dejeuner', 'sale', 'poele', 'monde', 'express']::text[]),
  ('beans-on-toast', 'Beans on toast : haricots blancs à la tomate sur pain grillé', 'Le petit-déjeuner anglais le plus simple : des haricots blancs réchauffés dans une sauce tomate douce, versés sur du pain grillé beurré. Prêt le temps de griller le pain.', 'Les haricots à la tomate se gardent 3 jours au réfrigérateur : en faire d''avance.', 2, 3, 7, array['petit-dejeuner', 'sale', 'monde', 'express', 'economique']::text[]),
  ('cheese-on-toast-tomate', 'Cheese on toast à la tomate et à la moutarde', 'Des tartines tartinées d''un peu de moutarde, couvertes de tomate et de cheddar, gratinées quelques minutes sous le gril. Le classique anglais pour les matins pressés.', 'À manger tout de suite.', 2, 3, 5, array['petit-dejeuner', 'sale', 'four', 'monde', 'express', 'economique']::text[]),
  ('toast-mozzarella-tomate-pesto', 'Toasts mozzarella, tomate et pesto', 'Des tartines de pain grillé avec du pesto, de la tomate et de la mozzarella, passées sous le gril jusqu''à ce que le fromage file. Un air d''Italie en dix minutes.', 'À manger tout de suite.', 2, 4, 5, array['petit-dejeuner', 'sale', 'four', 'monde', 'express']::text[]),
  ('bol-riz-thon-mayo-ciboulette', 'Bol de riz au thon, mayonnaise et ciboulette', 'Inspiré des onigiri japonais au thon-mayo, en bol : du riz chaud, du thon émietté avec un peu de mayonnaise et de sauce soja, de la ciboulette et des graines de sésame. Cinq minutes avec un sachet de riz.', 'Le thon-mayo se garde 2 jours au réfrigérateur dans une boîte fermée.', 2, 4, 2, array['petit-dejeuner', 'sale', 'monde', 'express', 'anti-gaspi']::text[]),
  ('banh-mi-oeuf-concombre-coriandre', 'Bánh mì du matin à l''œuf, concombre et coriandre', 'Le sandwich vietnamien du petit-déjeuner : une baguette garnie d''un œuf au plat, de concombre, de carotte râpée, de coriandre et d''un trait de sauce soja. Une poêle, dix minutes.', 'À manger tout de suite, ou à emporter enveloppé dans du papier.', 2, 5, 4, array['petit-dejeuner', 'sale', 'poele', 'monde', 'express']::text[]),
  ('wrap-jambon-fromage-frais-crudites', 'Wrap roulé au jambon, fromage frais et crudités', 'Une tortilla tartinée de fromage frais, garnie de jambon, de salade et de concombre, roulée serrée. Sans cuisson, à préparer la veille et à emporter.', 'Se prépare la veille : 1 jour au réfrigérateur, bien emballé dans du film.', 2, 6, 0, array['petit-dejeuner', 'sale', 'sans-cuisson', 'express', 'lunch-box']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('pan-con-tomate-jambon-cru', 'pain', 120, 'g', false, '4 tranches de pain de campagne', 0),
  ('pan-con-tomate-jambon-cru', 'tomate', 2, 'piece', false, 'bien mûres', 1),
  ('pan-con-tomate-jambon-cru', 'jambon-cru', 60, 'g', false, '4 tranches', 2),
  ('pan-con-tomate-jambon-cru', 'ail', 1, 'piece', false, null, 3),
  ('pan-con-tomate-jambon-cru', 'huile-olive', 2, 'tbsp', false, null, 4),
  ('pan-con-tomate-jambon-cru', 'sel', null, null, true, null, 5),
  ('assiette-kahvalti-feta-olives-oeuf', 'oeuf', 2, 'piece', false, null, 0),
  ('assiette-kahvalti-feta-olives-oeuf', 'feta', 100, 'g', false, null, 1),
  ('assiette-kahvalti-feta-olives-oeuf', 'tomate', 2, 'piece', false, null, 2),
  ('assiette-kahvalti-feta-olives-oeuf', 'concombre', 0.5, 'piece', false, null, 3),
  ('assiette-kahvalti-feta-olives-oeuf', 'olive', 40, 'g', false, null, 4),
  ('assiette-kahvalti-feta-olives-oeuf', 'pain', 100, 'g', false, null, 5),
  ('assiette-kahvalti-feta-olives-oeuf', 'huile-olive', 1, 'tbsp', false, null, 6),
  ('assiette-kahvalti-feta-olives-oeuf', 'menthe', null, null, true, null, 7),
  ('assiette-kahvalti-feta-olives-oeuf', 'piment', null, null, true, null, 8),
  ('tartines-gouda-concombre-tomate', 'pain', 120, 'g', false, '4 tranches de pain complet', 0),
  ('tartines-gouda-concombre-tomate', 'gouda', 80, 'g', false, 'en fines tranches', 1),
  ('tartines-gouda-concombre-tomate', 'concombre', 0.5, 'piece', false, null, 2),
  ('tartines-gouda-concombre-tomate', 'tomate', 1, 'piece', false, null, 3),
  ('tartines-gouda-concombre-tomate', 'beurre', 15, 'g', false, null, 4),
  ('tartines-gouda-concombre-tomate', 'poivre', null, null, true, null, 5),
  ('tartines-fromage-frais-radis-ciboulette', 'pain', 120, 'g', false, '4 tranches de pain de seigle ou complet', 0),
  ('tartines-fromage-frais-radis-ciboulette', 'fromage-frais', 120, 'g', false, null, 1),
  ('tartines-fromage-frais-radis-ciboulette', 'radis', 80, 'g', false, null, 2),
  ('tartines-fromage-frais-radis-ciboulette', 'ciboulette', 10, 'g', false, null, 3),
  ('tartines-fromage-frais-radis-ciboulette', 'sel', null, null, true, null, 4),
  ('tartines-fromage-frais-radis-ciboulette', 'poivre', null, null, true, null, 5),
  ('molletes-haricots-fromage', 'pain', 140, 'g', false, '2 morceaux de baguette ouverts en deux', 0),
  ('molletes-haricots-fromage', 'haricot-rouge', 200, 'g', false, 'égouttés', 1),
  ('molletes-haricots-fromage', 'cheddar', 60, 'g', false, 'râpé', 2),
  ('molletes-haricots-fromage', 'tomate', 1, 'piece', false, null, 3),
  ('molletes-haricots-fromage', 'cumin', null, null, true, null, 4),
  ('molletes-haricots-fromage', 'coriandre', null, null, true, null, 5),
  ('molletes-haricots-fromage', 'piment', null, null, true, null, 6),
  ('molletes-haricots-fromage', 'sel', null, null, true, null, 7),
  ('quesadilla-oeuf-fromage', 'tortilla', 2, 'piece', false, null, 0),
  ('quesadilla-oeuf-fromage', 'oeuf', 3, 'piece', false, null, 1),
  ('quesadilla-oeuf-fromage', 'cheddar', 50, 'g', false, 'râpé', 2),
  ('quesadilla-oeuf-fromage', 'huile-olive', 1, 'tsp', false, null, 3),
  ('quesadilla-oeuf-fromage', 'ciboulette', null, null, true, null, 4),
  ('quesadilla-oeuf-fromage', 'piment', null, null, true, null, 5),
  ('quesadilla-oeuf-fromage', 'sel', null, null, true, null, 6),
  ('beans-on-toast', 'haricot-blanc', 250, 'g', false, 'égouttés', 0),
  ('beans-on-toast', 'coulis-tomate', 150, 'g', false, null, 1),
  ('beans-on-toast', 'pain', 120, 'g', false, '4 tranches', 2),
  ('beans-on-toast', 'beurre', 10, 'g', false, null, 3),
  ('beans-on-toast', 'sucre', 2, 'g', false, null, 4),
  ('beans-on-toast', 'paprika', null, null, true, null, 5),
  ('beans-on-toast', 'cheddar', 30, 'g', true, null, 6),
  ('beans-on-toast', 'sel', null, null, true, null, 7),
  ('beans-on-toast', 'poivre', null, null, true, null, 8),
  ('cheese-on-toast-tomate', 'pain', 120, 'g', false, '4 tranches', 0),
  ('cheese-on-toast-tomate', 'cheddar', 80, 'g', false, 'râpé ou en tranches', 1),
  ('cheese-on-toast-tomate', 'tomate', 1, 'piece', false, null, 2),
  ('cheese-on-toast-tomate', 'moutarde', 10, 'g', false, null, 3),
  ('cheese-on-toast-tomate', 'poivre', null, null, true, null, 4),
  ('toast-mozzarella-tomate-pesto', 'pain', 120, 'g', false, '4 tranches', 0),
  ('toast-mozzarella-tomate-pesto', 'mozzarella', 1, 'piece', false, null, 1),
  ('toast-mozzarella-tomate-pesto', 'tomate', 1, 'piece', false, null, 2),
  ('toast-mozzarella-tomate-pesto', 'pesto', 30, 'g', false, null, 3),
  ('toast-mozzarella-tomate-pesto', 'basilic', null, null, true, null, 4),
  ('toast-mozzarella-tomate-pesto', 'poivre', null, null, true, null, 5),
  ('bol-riz-thon-mayo-ciboulette', 'riz-cuit-sachet', 250, 'g', false, 'ou un reste de riz cuit', 0),
  ('bol-riz-thon-mayo-ciboulette', 'thon-boite', 140, 'g', false, 'égoutté', 1),
  ('bol-riz-thon-mayo-ciboulette', 'mayonnaise', 30, 'g', false, null, 2),
  ('bol-riz-thon-mayo-ciboulette', 'sauce-soja', 1, 'tbsp', false, null, 3),
  ('bol-riz-thon-mayo-ciboulette', 'ciboulette', 5, 'g', false, null, 4),
  ('bol-riz-thon-mayo-ciboulette', 'graine-sesame', 5, 'g', true, null, 5),
  ('bol-riz-thon-mayo-ciboulette', 'concombre', 0.5, 'piece', true, null, 6),
  ('banh-mi-oeuf-concombre-coriandre', 'pain', 160, 'g', false, '2 morceaux de baguette', 0),
  ('banh-mi-oeuf-concombre-coriandre', 'oeuf', 2, 'piece', false, null, 1),
  ('banh-mi-oeuf-concombre-coriandre', 'concombre', 0.5, 'piece', false, null, 2),
  ('banh-mi-oeuf-concombre-coriandre', 'carotte-rapee', 60, 'g', false, null, 3),
  ('banh-mi-oeuf-concombre-coriandre', 'sauce-soja', 1, 'tbsp', false, null, 4),
  ('banh-mi-oeuf-concombre-coriandre', 'mayonnaise', 15, 'g', false, null, 5),
  ('banh-mi-oeuf-concombre-coriandre', 'coriandre', 5, 'g', false, null, 6),
  ('banh-mi-oeuf-concombre-coriandre', 'huile-tournesol', 1, 'tsp', false, null, 7),
  ('banh-mi-oeuf-concombre-coriandre', 'piment', null, null, true, null, 8),
  ('wrap-jambon-fromage-frais-crudites', 'tortilla', 2, 'piece', false, null, 0),
  ('wrap-jambon-fromage-frais-crudites', 'jambon', 4, 'piece', false, '4 tranches', 1),
  ('wrap-jambon-fromage-frais-crudites', 'fromage-frais', 80, 'g', false, null, 2),
  ('wrap-jambon-fromage-frais-crudites', 'concombre', 0.5, 'piece', false, null, 3),
  ('wrap-jambon-fromage-frais-crudites', 'salade', 0.25, 'piece', false, 'quelques feuilles', 4),
  ('wrap-jambon-fromage-frais-crudites', 'ciboulette', null, null, true, null, 5),
  ('wrap-jambon-fromage-frais-crudites', 'poivre', null, null, true, null, 6)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('pan-con-tomate-jambon-cru', 1, 'Griller les tranches de pain jusqu''à ce qu''elles soient bien dorées.'),
  ('pan-con-tomate-jambon-cru', 2, 'Frotter chaque tranche encore chaude avec la gousse d''ail coupée en deux.'),
  ('pan-con-tomate-jambon-cru', 3, 'Couper les tomates en deux et les frotter fort sur le pain, face coupée, jusqu''à ce qu''il ne reste que la peau.'),
  ('pan-con-tomate-jambon-cru', 4, 'Arroser d''huile d''olive, saler et poser le jambon cru dessus.'),
  ('assiette-kahvalti-feta-olives-oeuf', 1, 'Cuire les œufs 9 minutes dans l''eau bouillante, puis les rafraîchir et les écaler.'),
  ('assiette-kahvalti-feta-olives-oeuf', 2, 'Pendant ce temps, couper les tomates en quartiers, le concombre en bâtonnets et la feta en tranches.'),
  ('assiette-kahvalti-feta-olives-oeuf', 3, 'Disposer le tout dans les assiettes avec les olives et l''œuf coupé en deux.'),
  ('assiette-kahvalti-feta-olives-oeuf', 4, 'Arroser la feta d''huile d''olive, ajouter la menthe et le piment, et servir avec le pain.'),
  ('tartines-gouda-concombre-tomate', 1, 'Beurrer les tranches de pain.'),
  ('tartines-gouda-concombre-tomate', 2, 'Couvrir de tranches de gouda.'),
  ('tartines-gouda-concombre-tomate', 3, 'Ajouter le concombre et la tomate en fines rondelles, poivrer et servir.'),
  ('tartines-fromage-frais-radis-ciboulette', 1, 'Tartiner généreusement le pain de fromage frais.'),
  ('tartines-fromage-frais-radis-ciboulette', 2, 'Couvrir de radis coupés en fines rondelles.'),
  ('tartines-fromage-frais-radis-ciboulette', 3, 'Parsemer de ciboulette ciselée, saler, poivrer et servir.'),
  ('molletes-haricots-fromage', 1, 'Allumer le gril du four.'),
  ('molletes-haricots-fromage', 2, 'Écraser les haricots à la fourchette avec le cumin et une pincée de sel.'),
  ('molletes-haricots-fromage', 3, 'Tartiner le pain de haricots et parsemer de fromage.'),
  ('molletes-haricots-fromage', 4, 'Passer 5 à 6 minutes sous le gril, jusqu''à ce que le fromage soit fondu et doré.'),
  ('molletes-haricots-fromage', 5, 'Servir avec la tomate en petits dés, la coriandre et le piment.'),
  ('quesadilla-oeuf-fromage', 1, 'Battre les œufs avec une pincée de sel et la ciboulette ciselée.'),
  ('quesadilla-oeuf-fromage', 2, 'Verser la moitié des œufs dans la poêle huilée à feu moyen et poser aussitôt une tortilla dessus.'),
  ('quesadilla-oeuf-fromage', 3, 'Cuire 1 à 2 minutes, jusqu''à ce que l''œuf soit pris et colle à la tortilla, puis retourner.'),
  ('quesadilla-oeuf-fromage', 4, 'Parsemer de fromage sur une moitié, plier en deux et cuire encore 1 minute de chaque côté, jusqu''à ce que le fromage fonde.'),
  ('quesadilla-oeuf-fromage', 5, 'Refaire de même avec la seconde tortilla et servir coupé en triangles.'),
  ('beans-on-toast', 1, 'Réchauffer les haricots avec le coulis, le sucre, le paprika et une pincée de sel, 5 minutes à feu moyen, jusqu''à ce que la sauce épaississe.'),
  ('beans-on-toast', 2, 'Pendant ce temps, griller et beurrer le pain.'),
  ('beans-on-toast', 3, 'Verser les haricots sur les tartines, poivrer et parsemer de cheddar râpé si on veut.'),
  ('cheese-on-toast-tomate', 1, 'Allumer le gril du four et griller légèrement le pain.'),
  ('cheese-on-toast-tomate', 2, 'Tartiner d''un peu de moutarde, couvrir de rondelles de tomate puis de cheddar.'),
  ('cheese-on-toast-tomate', 3, 'Passer 4 à 5 minutes sous le gril, jusqu''à ce que le fromage bouillonne et dore.'),
  ('cheese-on-toast-tomate', 4, 'Poivrer et servir aussitôt.'),
  ('toast-mozzarella-tomate-pesto', 1, 'Allumer le gril du four.'),
  ('toast-mozzarella-tomate-pesto', 2, 'Tartiner le pain de pesto, puis le couvrir de rondelles de tomate et de tranches de mozzarella.'),
  ('toast-mozzarella-tomate-pesto', 3, 'Passer 4 à 5 minutes sous le gril, jusqu''à ce que la mozzarella fonde et commence à dorer.'),
  ('toast-mozzarella-tomate-pesto', 4, 'Poivrer, ajouter le basilic et servir.'),
  ('bol-riz-thon-mayo-ciboulette', 1, 'Réchauffer le riz 2 minutes au micro-ondes ou à la poêle.'),
  ('bol-riz-thon-mayo-ciboulette', 2, 'Émietter le thon avec la mayonnaise et la sauce soja.'),
  ('bol-riz-thon-mayo-ciboulette', 3, 'Répartir le riz dans deux bols, ajouter le thon et le concombre en dés.'),
  ('bol-riz-thon-mayo-ciboulette', 4, 'Parsemer de ciboulette et de sésame et servir.'),
  ('banh-mi-oeuf-concombre-coriandre', 1, 'Cuire les œufs au plat 3 à 4 minutes dans la poêle huilée à feu moyen, jusqu''à ce que le blanc soit pris et les bords dorés.'),
  ('banh-mi-oeuf-concombre-coriandre', 2, 'Ouvrir la baguette et tartiner l''intérieur de mayonnaise.'),
  ('banh-mi-oeuf-concombre-coriandre', 3, 'Garnir de concombre en bâtonnets, de carotte râpée et de l''œuf.'),
  ('banh-mi-oeuf-concombre-coriandre', 4, 'Arroser de sauce soja, ajouter la coriandre et le piment, et refermer.'),
  ('wrap-jambon-fromage-frais-crudites', 1, 'Tartiner chaque tortilla de fromage frais jusqu''au bord.'),
  ('wrap-jambon-fromage-frais-crudites', 2, 'Couvrir de jambon, de feuilles de salade et de bâtonnets de concombre, puis poivrer.'),
  ('wrap-jambon-fromage-frais-crudites', 3, 'Rouler bien serré, couper en deux et servir, ou envelopper pour emporter.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('pan-con-tomate-jambon-cru', 'assiette-kahvalti-feta-olives-oeuf', 'tartines-gouda-concombre-tomate', 'tartines-fromage-frais-radis-ciboulette', 'molletes-haricots-fromage', 'quesadilla-oeuf-fromage', 'beans-on-toast', 'cheese-on-toast-tomate', 'toast-mozzarella-tomate-pesto', 'bol-riz-thon-mayo-ciboulette', 'banh-mi-oeuf-concombre-coriandre', 'wrap-jambon-fromage-frais-crudites')) <> 85 then
    raise exception 'Lignes d''ingrédients manquantes dans le vingt-neuvième lot de recettes.';
  end if;
end;
$$;
