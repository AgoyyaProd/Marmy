-- 0155 — Recettes remises dans leur version d'origine : desserts italiens du lot 57.
-- Fichier GÉNÉRÉ par scripts/generate-recipes-fix1.py depuis scripts/data/recipes-fix1.py.
-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite
-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.
-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.
-- 5 recettes, 37 lignes d'ingrédients, 25 étapes, 8 nouveaux ingrédients.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('cafe', 'Café expresso', 'boissons', 'volume', 1.0, null),
  ('marsala', 'Marsala', 'condiments', 'volume', 1.0, null),
  ('pignon', 'Pignons de pin', 'epicerie_salee', 'mass', null, null),
  ('romarin', 'Romarin frais', 'epices_herbes', 'mass', null, null),
  ('biscuit-cuillere', 'Biscuits à la cuillère', 'epicerie_sucree', 'mass', null, null),
  ('gelatine', 'Gélatine en feuilles', 'epicerie_sucree', 'mass', null, null),
  ('amaretti', 'Amaretti', 'epicerie_sucree', 'mass', null, null),
  ('glace-vanille', 'Glace à la vanille', 'oeufs_laitiers', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('cafe', 'cafe'),
  ('cafe expresso', 'cafe'),
  ('expresso', 'cafe'),
  ('espresso', 'cafe'),
  ('cafe serre', 'cafe'),
  ('cafe noir', 'cafe'),
  ('cafe fort', 'cafe'),
  ('marsala', 'marsala'),
  ('vin de marsala', 'marsala'),
  ('marsala sec', 'marsala'),
  ('marsala doux', 'marsala'),
  ('pignon', 'pignon'),
  ('pignons', 'pignon'),
  ('pignons de pin', 'pignon'),
  ('pignon de pin', 'pignon'),
  ('pinoli', 'pignon'),
  ('romarin', 'romarin'),
  ('romarin frais', 'romarin'),
  ('brin de romarin', 'romarin'),
  ('brins de romarin', 'romarin'),
  ('biscuit a la cuillere', 'biscuit-cuillere'),
  ('biscuits a la cuillere', 'biscuit-cuillere'),
  ('biscuits cuillere', 'biscuit-cuillere'),
  ('boudoirs', 'biscuit-cuillere'),
  ('boudoir', 'biscuit-cuillere'),
  ('savoiardi', 'biscuit-cuillere'),
  ('gelatine', 'gelatine'),
  ('gelatine en feuilles', 'gelatine'),
  ('feuilles de gelatine', 'gelatine'),
  ('feuille de gelatine', 'gelatine'),
  ('gelatine alimentaire', 'gelatine'),
  ('amaretti', 'amaretti'),
  ('amarettis', 'amaretti'),
  ('biscuits amaretti', 'amaretti'),
  ('glace vanille', 'glace-vanille'),
  ('glace a la vanille', 'glace-vanille'),
  ('creme glacee vanille', 'glace-vanille'),
  ('creme glacee a la vanille', 'glace-vanille'),
  ('gelato vanille', 'glace-vanille')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

-- Vendus au rayon surgelés : rangés à part sur la liste de courses, au congélateur.
update public.ingredients set is_frozen = true where slug in ('glace-vanille');

insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)
select i.id, v.diet from (values
  ('biscuit-cuillere', 'vegan'),
  ('gelatine', 'vegetarian'),
  ('gelatine', 'vegan'),
  ('gelatine', 'pescetarian'),
  ('gelatine', 'no_pork'),
  ('amaretti', 'vegan'),
  ('glace-vanille', 'vegan')
) as v(slug, diet) join public.ingredients i on i.slug = v.slug;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.allergen from (values
  ('marsala', 'sulphites'),
  ('pignon', 'tree_nuts'),
  ('biscuit-cuillere', 'gluten'),
  ('biscuit-cuillere', 'eggs'),
  ('amaretti', 'tree_nuts'),
  ('amaretti', 'eggs'),
  ('glace-vanille', 'milk')
) as v(slug, allergen) join public.ingredients i on i.slug = v.slug;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('cafe'),
  ('marsala'),
  ('pignon'),
  ('romarin'),
  ('biscuit-cuillere'),
  ('gelatine'),
  ('amaretti'),
  ('glace-vanille')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('cafe', 18071, 'Café expresso, non instantané, sans sucres ajoutés, prêt à boire', 6.54, 0.25, 1.16, 0.0, 0.2, 0.092, 0.0, 0.0071),
  ('marsala', 1015, 'Marsala', 211.0, 0.1, 27.9, 27.9, 0.0, 0.0, 0.0, 0.01),
  ('pignon', 15025, 'Pignon de pin', 712.0, 13.7, 2.93, 1.83, 68.4, 4.9, 10.0, 0.023),
  ('romarin', 11068, 'Romarin, frais', 121.0, 3.31, 6.6, null, 5.86, 2.84, 14.1, 0.065),
  ('biscuit-cuillere', 24430, 'Biscuit sec aux oeufs à la cuillère (cuiller) ou boudoir', 366.0, 7.75, 74.5, 48.8, 3.4, 1.17, 2.9, 0.3),
  ('gelatine', 11007, 'Gélatine, sèche', 348.0, 86.9, 0.0, 0.0, 0.1, 0.036, 0.0, 0.75),
  ('glace-vanille', 39515, 'Glace ou crème glacée, en bac', 191.0, 2.55, 26.1, 21.9, 8.4, 5.44, 0.0, 0.12)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

-- Absents de Ciqual : médiane des produits référencés sur Open Food Facts (ODbL), pour 100 g.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('amaretti', 436.0, 8.6, 68.0, 57.0, 10.8, 1.2, 3.0, 0.12, 'Médiane de 39 amaretti référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 22 produits.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;

update public.recipes r set slug = v.slug, title = v.title, description = v.description,
  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,
  rest_minutes = v.rest, tags = v.tags
from (values
  ('tiramisu-fraises-biscuits-cuillere-maison', 'tiramisu-classique-cafe-mascarpone', 'Tiramisu classique au café et au mascarpone', 'Le tiramisu de Trévise tel qu''on le fait en Italie : des biscuits à la cuillère trempés dans un café serré, en couches avec une crème mousseuse de mascarpone, de jaunes et de blancs montés, sous une pluie de cacao amer. Le marsala dans le café est facultatif.', 'Se garde 2 jours au réfrigérateur ; les œufs sont crus, à préparer avec des œufs très frais.', 8, 30, 0, array['dessert', 'sans-cuisson', 'monde']::text[], 360),
  ('zabaione-vin-blanc-fraises', 'zabaione-marsala-fraises', 'Zabaione au marsala et aux fraises', 'La crème mousseuse des trattorias, fouettée minute au bain-marie : des jaunes d''œufs et du sucre montés avec du marsala jusqu''à devenir une mousse tiède et légère, versée sur des fraises.', 'Se sert tout de suite ; il retombe en refroidissant.', 4, 15, 10, array['dessert', 'monde']::text[], 0),
  ('torta-della-nonna-creme-citron-amandes', 'torta-della-nonna-creme-citron-pignons', 'Torta della nonna, tarte à la crème pâtissière au citron et aux pignons', 'La « tarte de la grand-mère » des pâtisseries toscanes : deux couches de pâte sablée enfermant une crème pâtissière parfumée au citron, couverte de pignons et de sucre glace.', 'Se garde 3 jours au réfrigérateur.', 8, 40, 40, array['dessert', 'four', 'monde']::text[], 60),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'pesche-ripiene-peches-farcies-amaretti-cacao', 'Pesche ripiene, pêches farcies aux amaretti et au cacao', 'Le dessert d''été du Piémont : des demi-pêches creusées, garnies d''une farce de leur chair, d''amaretti émiettés, de cacao, de sucre et de jaune d''œuf, rôties au four au vin blanc jusqu''à être fondantes.', 'Se gardent 2 jours au réfrigérateur ; se mangent aussi froides.', 4, 20, 35, array['dessert', 'four', 'monde']::text[], 0),
  ('castagnaccio-farine-chataigne-raisins-noix', 'castagnaccio-chataigne-pignons-noix-romarin', 'Castagnaccio, galette toscane à la farine de châtaigne, aux pignons, aux noix et au romarin', 'Le gâteau d''automne des montagnes de Toscane, sans sucre ajouté ni œuf : une pâte fine de farine de châtaigne, d''eau et d''huile d''olive, parsemée de raisins secs, de pignons, de noix et d''aiguilles de romarin, cuite jusqu''à ce que le dessus se craquelle.', 'Se garde 3 jours à température ambiante, couvert.', 8, 15, 35, array['dessert', 'four', 'monde']::text[], 0)
) as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)
where r.slug = v.old_slug and r.household_id is null;

do $$
begin
  if (select count(*) from public.recipes where slug in ('tiramisu-classique-cafe-mascarpone', 'zabaione-marsala-fraises', 'torta-della-nonna-creme-citron-pignons', 'pesche-ripiene-peches-farcies-amaretti-cacao', 'castagnaccio-chataigne-pignons-noix-romarin') and household_id is null) <> 5 then
    raise exception 'Recette à corriger introuvable.';
  end if;
end;
$$;

delete from public.recipe_ingredients ri using public.recipes r
where r.id = ri.recipe_id and r.household_id is null and r.slug in ('tiramisu-classique-cafe-mascarpone', 'zabaione-marsala-fraises', 'torta-della-nonna-creme-citron-pignons', 'pesche-ripiene-peches-farcies-amaretti-cacao', 'castagnaccio-chataigne-pignons-noix-romarin');

delete from public.recipe_steps st using public.recipes r
where r.id = st.recipe_id and r.household_id is null and r.slug in ('tiramisu-classique-cafe-mascarpone', 'zabaione-marsala-fraises', 'torta-della-nonna-creme-citron-pignons', 'pesche-ripiene-peches-farcies-amaretti-cacao', 'castagnaccio-chataigne-pignons-noix-romarin');

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('tiramisu-classique-cafe-mascarpone', 'mascarpone', 500, 'g', false, null, 0),
  ('tiramisu-classique-cafe-mascarpone', 'oeuf', 4, 'piece', false, 'jaunes et blancs séparés', 1),
  ('tiramisu-classique-cafe-mascarpone', 'sucre', 100, 'g', false, null, 2),
  ('tiramisu-classique-cafe-mascarpone', 'biscuit-cuillere', 300, 'g', false, null, 3),
  ('tiramisu-classique-cafe-mascarpone', 'cafe', 300, 'ml', false, 'serré, refroidi', 4),
  ('tiramisu-classique-cafe-mascarpone', 'marsala', 4, 'cl', true, 'dans le café', 5),
  ('tiramisu-classique-cafe-mascarpone', 'cacao', 15, 'g', false, null, 6),
  ('zabaione-marsala-fraises', 'oeuf', 4, 'piece', false, 'les jaunes', 0),
  ('zabaione-marsala-fraises', 'sucre', 70, 'g', false, null, 1),
  ('zabaione-marsala-fraises', 'marsala', 8, 'cl', false, null, 2),
  ('zabaione-marsala-fraises', 'fraise', 400, 'g', false, null, 3),
  ('zabaione-marsala-fraises', 'sucre-glace', 10, 'g', false, null, 4),
  ('zabaione-marsala-fraises', 'jus-citron', 1, 'tbsp', false, null, 5),
  ('torta-della-nonna-creme-citron-pignons', 'farine', 340, 'g', false, 'dont 40 g pour la crème', 0),
  ('torta-della-nonna-creme-citron-pignons', 'beurre', 150, 'g', false, 'froid', 1),
  ('torta-della-nonna-creme-citron-pignons', 'sucre', 200, 'g', false, 'dont 100 g pour la crème', 2),
  ('torta-della-nonna-creme-citron-pignons', 'oeuf', 5, 'piece', false, 'dont 3 jaunes pour la crème', 3),
  ('torta-della-nonna-creme-citron-pignons', 'lait', 500, 'ml', false, null, 4),
  ('torta-della-nonna-creme-citron-pignons', 'citron', 1, 'piece', false, 'le zeste', 5),
  ('torta-della-nonna-creme-citron-pignons', 'levure-chimique', 4, 'g', false, null, 6),
  ('torta-della-nonna-creme-citron-pignons', 'pignon', 50, 'g', false, null, 7),
  ('torta-della-nonna-creme-citron-pignons', 'sucre-glace', 15, 'g', false, null, 8),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'peche', 4, 'piece', false, 'bien mûres', 0),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'amaretti', 100, 'g', false, null, 1),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'cacao', 10, 'g', false, null, 2),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'sucre', 30, 'g', false, null, 3),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'oeuf', 1, 'piece', false, 'le jaune', 4),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'beurre', 20, 'g', false, null, 5),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 'vin-blanc', 100, 'ml', false, null, 6),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'farine-chataigne', 300, 'g', false, null, 0),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'eau', 400, 'ml', false, null, 1),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'huile-olive', 4, 'tbsp', false, null, 2),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'raisin-sec', 50, 'g', false, null, 3),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'pignon', 30, 'g', false, null, 4),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'noix', 40, 'g', false, null, 5),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'romarin', 2, 'g', false, 'les aiguilles', 6),
  ('castagnaccio-chataigne-pignons-noix-romarin', 'sel', 1, 'g', false, null, 7)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe and r.household_id is null
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('tiramisu-classique-cafe-mascarpone', 1, 'Préparer le café, y ajouter le marsala si on en met, et le laisser refroidir complètement dans une assiette creuse.'),
  ('tiramisu-classique-cafe-mascarpone', 2, 'Fouetter les jaunes avec le sucre, 4 minutes, jusqu''à ce qu''ils blanchissent et forment un ruban, puis ajouter le mascarpone et fouetter jusqu''à une crème lisse.'),
  ('tiramisu-classique-cafe-mascarpone', 3, 'Monter les blancs en neige ferme et les incorporer délicatement à la crème en trois fois, en soulevant la masse.'),
  ('tiramisu-classique-cafe-mascarpone', 4, 'Tremper rapidement chaque biscuit dans le café, une seconde de chaque côté, et monter dans un plat une couche de biscuits puis une couche de crème, deux fois, en finissant par la crème.'),
  ('tiramisu-classique-cafe-mascarpone', 5, 'Couvrir et garder au moins 6 heures au frais, puis saupoudrer de cacao au tamis juste avant de servir.'),
  ('zabaione-marsala-fraises', 1, 'Couper les fraises et les mélanger avec le sucre glace et le jus de citron.'),
  ('zabaione-marsala-fraises', 2, 'Fouetter les jaunes et le sucre dans un saladier, 2 minutes, jusqu''à ce qu''ils blanchissent.'),
  ('zabaione-marsala-fraises', 3, 'Poser le saladier sur une casserole d''eau frémissante et ajouter le marsala petit à petit en fouettant sans arrêt.'),
  ('zabaione-marsala-fraises', 4, 'Fouetter 8 minutes, jusqu''à ce que la crème triple de volume, soit mousseuse et laisse un ruban.'),
  ('zabaione-marsala-fraises', 5, 'Répartir les fraises dans des coupes et verser le zabaione tiède par-dessus ; servir aussitôt.'),
  ('torta-della-nonna-creme-citron-pignons', 1, 'Sabler la plus grande partie de la farine avec le beurre et la levure, ajouter une partie du sucre et deux œufs, rassembler et garder 30 minutes au frais.'),
  ('torta-della-nonna-creme-citron-pignons', 2, 'Chauffer le lait avec le zeste ; fouetter les trois jaunes avec le reste du sucre et de la farine, verser le lait chaud dessus, et cuire 3 minutes en fouettant, jusqu''à ce que la crème épaississe ; la laisser refroidir filmée au contact.'),
  ('torta-della-nonna-creme-citron-pignons', 3, 'Préchauffer le four à 170 °C ; foncer un moule avec un peu plus de la moitié de la pâte et le garnir de crème.'),
  ('torta-della-nonna-creme-citron-pignons', 4, 'Couvrir du reste de pâte étalée, souder les bords, piquer et parsemer de pignons en les enfonçant légèrement.'),
  ('torta-della-nonna-creme-citron-pignons', 5, 'Cuire 40 minutes, jusqu''à ce que la tarte soit bien dorée et les pignons blonds, laisser refroidir et saupoudrer de sucre glace.'),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 1, 'Préchauffer le four à 180 °C ; couper les pêches en deux, retirer le noyau et creuser un peu la chair.'),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 2, 'Émietter les amaretti, en gardant quelques morceaux pour le dessus, et les écraser avec la chair prélevée, le cacao, le sucre et le jaune, jusqu''à une farce épaisse.'),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 3, 'Garnir les demi-pêches, les poser dans un plat beurré et les parsemer des morceaux d''amaretti gardés et de noisettes de beurre.'),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 4, 'Verser le vin au fond du plat et cuire 30 à 35 minutes, jusqu''à ce que les pêches soient tendres et la farce dorée.'),
  ('pesche-ripiene-peches-farcies-amaretti-cacao', 5, 'Servir tièdes ou froides, arrosées du jus de cuisson.'),
  ('castagnaccio-chataigne-pignons-noix-romarin', 1, 'Préchauffer le four à 190 °C ; tremper les raisins 10 minutes dans l''eau tiède et les égoutter.'),
  ('castagnaccio-chataigne-pignons-noix-romarin', 2, 'Fouetter la farine de châtaigne tamisée avec l''eau froide versée petit à petit, le sel et la moitié de l''huile, jusqu''à une pâte fluide et lisse.'),
  ('castagnaccio-chataigne-pignons-noix-romarin', 3, 'Ajouter la moitié des raisins et verser dans un moule huilé sur une épaisseur d''un doigt.'),
  ('castagnaccio-chataigne-pignons-noix-romarin', 4, 'Parsemer du reste des raisins, des pignons, des noix, des aiguilles de romarin et du reste d''huile.'),
  ('castagnaccio-chataigne-pignons-noix-romarin', 5, 'Cuire 30 à 35 minutes, jusqu''à ce que le dessus soit craquelé, et servir tiède.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe and r.household_id is null;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.household_id is null and r.slug in ('tiramisu-classique-cafe-mascarpone', 'zabaione-marsala-fraises', 'torta-della-nonna-creme-citron-pignons', 'pesche-ripiene-peches-farcies-amaretti-cacao', 'castagnaccio-chataigne-pignons-noix-romarin')) <> 37
    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id
      where r.household_id is null and r.slug in ('tiramisu-classique-cafe-mascarpone', 'zabaione-marsala-fraises', 'torta-della-nonna-creme-citron-pignons', 'pesche-ripiene-peches-farcies-amaretti-cacao', 'castagnaccio-chataigne-pignons-noix-romarin')) <> 25 then
    raise exception 'Lignes manquantes dans la correction de recettes.';
  end if;
end;
$$;
