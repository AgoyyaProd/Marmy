-- 0158 — Recettes remises dans leur version d'origine : Chine, Japon, Corée, Inde et houmous.
-- Fichier GÉNÉRÉ par scripts/generate-recipes-fix3.py depuis scripts/data/recipes-fix3.py.
-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite
-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.
-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.
-- 16 recettes, 182 lignes d'ingrédients, 79 étapes, 14 nouveaux ingrédients.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('anis-etoile', 'Anis étoilé (badiane)', 'epices_herbes', 'mass', null, null),
  ('poivre-sichuan', 'Poivre du Sichuan', 'epices_herbes', 'mass', null, null),
  ('vin-shaoxing', 'Vin de Shaoxing (vin de riz chinois)', 'condiments', 'mass', null, null),
  ('doubanjiang', 'Pâte de fèves pimentée (doubanjiang)', 'condiments', 'mass', null, null),
  ('doenjang', 'Doenjang (pâte de soja coréenne)', 'condiments', 'mass', null, null),
  ('mirin', 'Mirin', 'condiments', 'mass', null, null),
  ('sake', 'Saké', 'condiments', 'volume', 0.984, null),
  ('dashi', 'Dashi en poudre', 'condiments', 'mass', null, null),
  ('panko', 'Panko (chapelure japonaise)', 'epicerie_salee', 'mass', null, null),
  ('haricot-azuki', 'Haricots azukis', 'legumineuses', 'mass', null, null),
  ('lentille-urad', 'Lentilles noires urad', 'legumineuses', 'mass', null, null),
  ('noix-cajou', 'Noix de cajou', 'epicerie_salee', 'mass', null, null),
  ('cardamome', 'Cardamome en poudre', 'epices_herbes', 'mass', null, null),
  ('tahin', 'Tahin (purée de sésame)', 'epicerie_salee', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('anis etoile', 'anis-etoile'),
  ('badiane', 'anis-etoile'),
  ('etoile de badiane', 'anis-etoile'),
  ('etoiles de badiane', 'anis-etoile'),
  ('poivre du sichuan', 'poivre-sichuan'),
  ('poivre de sichuan', 'poivre-sichuan'),
  ('baies de sichuan', 'poivre-sichuan'),
  ('huajiao', 'poivre-sichuan'),
  ('vin de shaoxing', 'vin-shaoxing'),
  ('shaoxing', 'vin-shaoxing'),
  ('vin de riz chinois', 'vin-shaoxing'),
  ('vin jaune chinois', 'vin-shaoxing'),
  ('huadiao', 'vin-shaoxing'),
  ('doubanjiang', 'doubanjiang'),
  ('toban djan', 'doubanjiang'),
  ('pate de feves pimentee', 'doubanjiang'),
  ('pate de feves au piment', 'doubanjiang'),
  ('doenjang', 'doenjang'),
  ('pate de soja coreenne', 'doenjang'),
  ('pate de soja fermentee', 'doenjang'),
  ('mirin', 'mirin'),
  ('hon mirin', 'mirin'),
  ('aji mirin', 'mirin'),
  ('vin de riz doux', 'mirin'),
  ('sake', 'sake'),
  ('saké', 'sake'),
  ('sake de cuisine', 'sake'),
  ('alcool de riz', 'sake'),
  ('dashi', 'dashi'),
  ('dashi en poudre', 'dashi'),
  ('hondashi', 'dashi'),
  ('bouillon dashi', 'dashi'),
  ('panko', 'panko'),
  ('chapelure panko', 'panko'),
  ('chapelure japonaise', 'panko'),
  ('azuki', 'haricot-azuki'),
  ('azukis', 'haricot-azuki'),
  ('haricot azuki', 'haricot-azuki'),
  ('haricots azukis', 'haricot-azuki'),
  ('haricots azuki', 'haricot-azuki'),
  ('adzuki', 'haricot-azuki'),
  ('urad', 'lentille-urad'),
  ('urad dal', 'lentille-urad'),
  ('lentilles urad', 'lentille-urad'),
  ('lentilles noires', 'lentille-urad'),
  ('haricot mungo noir', 'lentille-urad'),
  ('black gram', 'lentille-urad'),
  ('noix de cajou', 'noix-cajou'),
  ('cajou', 'noix-cajou'),
  ('noix de cajou nature', 'noix-cajou'),
  ('anacarde', 'noix-cajou'),
  ('cardamome', 'cardamome'),
  ('cardamome en poudre', 'cardamome'),
  ('cardamome moulue', 'cardamome'),
  ('tahin', 'tahin'),
  ('tahini', 'tahin'),
  ('tahine', 'tahin'),
  ('puree de sesame', 'tahin'),
  ('creme de sesame', 'tahin'),
  ('pate de sesame', 'tahin')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)
select i.id, v.diet from (values
  ('dashi', 'vegetarian'),
  ('dashi', 'vegan')
) as v(slug, diet) join public.ingredients i on i.slug = v.slug;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.allergen from (values
  ('vin-shaoxing', 'gluten'),
  ('vin-shaoxing', 'sulphites'),
  ('doubanjiang', 'gluten'),
  ('doubanjiang', 'soy'),
  ('doenjang', 'soy'),
  ('dashi', 'fish'),
  ('panko', 'gluten'),
  ('noix-cajou', 'tree_nuts'),
  ('tahin', 'sesame')
) as v(slug, allergen) join public.ingredients i on i.slug = v.slug;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('anis-etoile'),
  ('poivre-sichuan'),
  ('vin-shaoxing'),
  ('doubanjiang'),
  ('doenjang'),
  ('mirin'),
  ('sake'),
  ('dashi'),
  ('panko'),
  ('haricot-azuki'),
  ('lentille-urad'),
  ('noix-cajou'),
  ('cardamome'),
  ('tahin')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('sake', 1026, 'Saké ou alcool de riz', 113.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.005),
  ('noix-cajou', 15054, 'Noix de cajou, grillée, sans sel ajouté', 618.0, 17.4, 21.3, 6.64, 48.1, 8.24, 8.4, 0.015),
  ('cardamome', 11075, 'Cardamome, poudre', 321.0, 10.8, 40.5, null, 6.7, null, 28.0, 0.045),
  ('tahin', 15203, 'Tahin ou purée de sésame', 631.0, 17.7, 13.8, 0.49, 53.4, 7.48, 7.0, 0.19)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

-- Absents de Ciqual : médiane des produits référencés sur Open Food Facts (ODbL), pour 100 g.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('vin-shaoxing', 108.0, 0.5, 1.8, 0.9, 0.25, 0.05, 0.25, 1.24, 'Médiane de 10 vins de Shaoxing de cuisine référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; protéines, sucres, lipides et acides gras saturés sur 8, sel sur 7, fibres sur 6.'),
  ('mirin', 255.55, 0.0, 59.0, 42.0, 0.0, 0.0, 0.0, 0.06, 'Médiane de 58 mirins référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; lipides sur 57, sucres sur 54, sel sur 51, acides gras saturés sur 44, fibres sur 18.'),
  ('panko', 366.67, 11.0, 75.0, 3.33, 1.5, 0.2, 3.57, 0.52, 'Médiane de 31 chapelures panko référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; glucides, lipides et sel sur 30, acides gras saturés sur 27, fibres sur 17.'),
  ('haricot-azuki', 311.0, 20.0, 50.2, 2.1, 0.5, 0.2, 12.7, 0.01, 'Médiane de 13 paquets d''azukis secs référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sel et fibres sur 10.'),
  ('lentille-urad', 340.71, 23.13, 60.0, 2.13, 1.43, 0.0, 20.0, 0.07, 'Médiane de 16 paquets d''urad dal référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 15, sel sur 14, sucres sur 11, acides gras saturés sur 10.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;

update public.recipes r set slug = v.slug, title = v.title, description = v.description,
  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,
  rest_minutes = v.rest, tags = v.tags
from (values
  ('canard-braise-soja-gingembre-pak-choi', 'canard-braise-soja-gingembre-pak-choi', 'Cuisses de canard braisées au soja, au gingembre et à l''anis étoilé', 'Le canard braisé des traiteurs du sud de la Chine : des cuisses dorées puis mijotées dans une sauce soja sucrée au gingembre, à l''anis étoilé, à la cannelle et à l''orange, jusqu''à ce que la chair se détache et que la peau soit laquée. Avec du riz et du pak choï.', 'Se garde 4 jours au réfrigérateur.', 4, 15, 100, array['plat', 'mijote', 'monde']::text[], 0),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'dan-dan-nouilles-porc-pimente-cacahuete', 'Nouilles dan dan au porc pimenté, à la pâte de sésame et au poivre du Sichuan', 'Les nouilles que les marchands du Sichuan portaient sur une palanche : des nouilles dans une sauce relevée au piment, à la sauce soja, au vinaigre, à la pâte de sésame et au poivre du Sichuan qui picote les lèvres, garnies de porc haché croustillant, de pak choï et de cacahuètes.', 'Meilleures tout juste faites ; le porc et la sauce se gardent 3 jours à part.', 4, 15, 20, array['plat', 'poele', 'monde']::text[], 0),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'dorayaki-crepes-epaisses-haricots-rouges', 'Dorayaki, pancakes japonais à la pâte d''azukis', 'Le goûter japonais : deux petits pancakes épais au miel, collés par une pâte sucrée d''azukis, l''anko, cuite maison.', 'Se gardent 2 jours dans une boîte, filmés ; l''anko, 5 jours au réfrigérateur.', 6, 30, 75, array['dessert', 'poele', 'mijote', 'monde']::text[], 15),
  ('gyudon-boeuf-oignons', 'gyudon-boeuf-oignons', 'Gyudon, bol de riz au bœuf et aux oignons', 'Le bol de riz japonais du quotidien : du bœuf émincé et des oignons mijotés quelques minutes dans un bouillon dashi sucré-salé au soja, au mirin, au saké et au gingembre.', 'Se garde 2 jours au réfrigérateur, la garniture à part du riz.', 4, 10, 20, array['plat', 'poele', 'monde', 'economique']::text[], 0),
  ('hong-shao-rou-porc-braise-rouge', 'hong-shao-rou-porc-braise-rouge', 'Hong shao rou, poitrine de porc braisée « rouge » au caramel et au soja', 'Le plat préféré de Mao, braisé dans toutes les familles du Hunan : des cubes de poitrine de porc dorés dans un caramel, puis mijotés longuement avec la sauce soja, le gingembre, l''anis étoilé, la cannelle et le vin de Shaoxing, jusqu''à ce qu''ils soient laqués et fondants. Avec du riz et du pak choï.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 20, 100, array['plat', 'mijote', 'monde']::text[], 0),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'hui-guo-rou-porc-deux-fois-cuit-poireau', 'Hui guo rou, porc « deux fois cuit » au poireau et au poivron', 'Le porc du Sichuan qu''on « remet dans la marmite » : un morceau de porc poché entier, refroidi, tranché finement puis sauté à feu vif jusqu''à ce qu''il se recroqueville, avec du poireau, du poivron, de l''ail et la pâte de fèves pimentée doubanjiang. Avec du riz.', 'Se garde 3 jours au réfrigérateur.', 4, 20, 45, array['plat', 'poele', 'monde']::text[], 0),
  ('katsudon-porc-pane-oeuf-riz', 'katsudon-porc-pane-oeuf-riz', 'Katsudon, porc pané au panko et à l''œuf sur riz', 'Le bol des étudiants japonais avant un examen : une escalope de porc panée au panko et frite, mijotée quelques instants dans un bouillon dashi au soja et au mirin avec de l''oignon, puis nappée d''œuf battu tout juste pris, posée sur du riz.', 'Meilleur tout juste fait.', 4, 25, 25, array['plat', 'poele', 'monde']::text[], 0),
  ('nikujaga-boeuf-pommes-de-terre', 'nikujaga-boeuf-pommes-de-terre', 'Nikujaga, bœuf et pommes de terre mijotés au dashi', 'Le plat « de maman » au Japon : du bœuf en fines tranches, des pommes de terre, des carottes et des oignons mijotés dans un bouillon dashi au soja, au mirin et au saké jusqu''à ce que les légumes en soient imprégnés.', 'Se garde 3 jours au réfrigérateur ; meilleur le lendemain.', 4, 20, 35, array['plat', 'mijote', 'monde', 'economique']::text[], 0),
  ('poulet-kung-pao-cacahuetes-piment', 'poulet-kung-pao-cacahuetes-piment', 'Poulet kung pao aux cacahuètes, au piment et au poivre du Sichuan', 'Le sauté le plus célèbre du Sichuan : des dés de poulet marinés, saisis à feu vif avec des piments secs, du poivre du Sichuan, de l''ail, du gingembre et des cacahuètes grillées, liés d''une sauce sucrée, salée et vinaigrée. Avec du riz.', 'Se garde 2 jours au réfrigérateur ; les cacahuètes ramollissent.', 4, 20, 15, array['plat', 'poele', 'monde']::text[], 15),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'san-bei-ji-poulet-trois-tasses-basilic', 'San bei ji, poulet « trois tasses » au basilic à la taïwanaise', 'Le poulet de Taïwan dont le nom vient des trois tasses d''origine, une d''huile de sésame, une de sauce soja et une de vin de riz : des morceaux de poulet mijotés avec beaucoup d''ail et de gingembre dans le vin de Shaoxing jusqu''à ce que la sauce caramélise, puis couverts de basilic. Avec du riz.', 'Se garde 3 jours au réfrigérateur ; le basilic noircit, en ajouter de frais.', 4, 15, 30, array['plat', 'mijote', 'monde']::text[], 0),
  ('gamjatang-porc-pommes-de-terre-chou', 'gamjatang-porc-pommes-de-terre-chou', 'Gamjatang, ragoût pimenté d''échine de porc aux pommes de terre', 'Le ragoût qu''on mange tard le soir à Séoul : de l''échine de porc mijotée jusqu''à fondre dans un bouillon rouge au gochujang, au doenjang et à l''ail, avec des pommes de terre entières, du chou et des graines de sésame.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 25, 120, array['plat', 'mijote', 'monde', 'batch-cooking']::text[], 0),
  ('dal-makhani-lentilles-haricots-beurre', 'dal-makhani-lentilles-haricots-beurre', 'Dal makhani, lentilles noires et haricots rouges au beurre et à la crème', 'Le dal crémeux des restaurants de Delhi, qu''on laisse mijoter des heures : des lentilles noires urad entières et des haricots rouges fondus dans une sauce de tomate, de beurre, de gingembre et d''ail, finie à la crème. Avec du riz.', 'Se garde 5 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 15, 110, array['plat', 'mijote', 'monde', 'batch-cooking']::text[], 480),
  ('korma-poulet-amande-yaourt', 'korma-poulet-amande-yaourt', 'Korma de poulet aux noix de cajou et au yaourt', 'Le curry doux et crémeux des cuisines mogholes : du poulet mijoté dans une sauce d''oignon fondu, de yaourt et de noix de cajou mixées, parfumée de cannelle et de gingembre, sans piquant. Avec du riz basmati.', 'Se garde 3 jours au réfrigérateur et 2 mois au congélateur.', 4, 20, 40, array['plat', 'mijote', 'monde']::text[], 0),
  ('kheer-riz-au-lait-amandes-raisins', 'kheer-riz-au-lait-amandes-raisins', 'Kheer, riz au lait indien à la cardamome, aux amandes et aux raisins', 'Le dessert des fêtes et des offrandes dans toute l''Inde : du riz basmati cuit très lentement dans le lait jusqu''à ce qu''il réduise et devienne crémeux, parfumé de cardamome, avec des amandes et des raisins secs.', 'Se garde 3 jours au réfrigérateur ; il épaissit au froid.', 6, 10, 60, array['dessert', 'mijote', 'monde']::text[], 20),
  ('houmous-maison', 'houmous-maison', 'Houmous maison', 'Un houmous crémeux aux pois chiches, au tahin, au citron et à l''ail, mixé longuement avec de l''eau glacée pour qu''il soit lisse et léger.', 'Se garde 4 jours au réfrigérateur, couvert d''un filet d''huile.', 6, 10, 0, array['boulangerie', 'express', 'monde', 'economique']::text[], 0),
  ('sabich-pain-aubergine-oeuf-houmous', 'sabich-pain-aubergine-oeuf-houmous', 'Sabich, pain garni d''aubergines rôties, d''œufs et de houmous', 'Le sandwich des Juifs irakiens devenu un classique de Tel-Aviv : du pain garni d''aubergines rôties, d''œufs durs, d''un houmous minute au tahin, d''une salade de tomates et de concombre au persil.', 'Les éléments se gardent 2 jours à part ; assembler au moment.', 4, 25, 30, array['plat', 'monde', 'economique']::text[], 0)
) as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)
where r.slug = v.old_slug and r.household_id is null;

do $$
begin
  if (select count(*) from public.recipes where slug in ('canard-braise-soja-gingembre-pak-choi', 'dan-dan-nouilles-porc-pimente-cacahuete', 'dorayaki-crepes-epaisses-haricots-rouges', 'gyudon-boeuf-oignons', 'hong-shao-rou-porc-braise-rouge', 'hui-guo-rou-porc-deux-fois-cuit-poireau', 'katsudon-porc-pane-oeuf-riz', 'nikujaga-boeuf-pommes-de-terre', 'poulet-kung-pao-cacahuetes-piment', 'san-bei-ji-poulet-trois-tasses-basilic', 'gamjatang-porc-pommes-de-terre-chou', 'dal-makhani-lentilles-haricots-beurre', 'korma-poulet-amande-yaourt', 'kheer-riz-au-lait-amandes-raisins', 'houmous-maison', 'sabich-pain-aubergine-oeuf-houmous') and household_id is null) <> 16 then
    raise exception 'Recette à corriger introuvable.';
  end if;
end;
$$;

delete from public.recipe_ingredients ri using public.recipes r
where r.id = ri.recipe_id and r.household_id is null and r.slug in ('canard-braise-soja-gingembre-pak-choi', 'dan-dan-nouilles-porc-pimente-cacahuete', 'dorayaki-crepes-epaisses-haricots-rouges', 'gyudon-boeuf-oignons', 'hong-shao-rou-porc-braise-rouge', 'hui-guo-rou-porc-deux-fois-cuit-poireau', 'katsudon-porc-pane-oeuf-riz', 'nikujaga-boeuf-pommes-de-terre', 'poulet-kung-pao-cacahuetes-piment', 'san-bei-ji-poulet-trois-tasses-basilic', 'gamjatang-porc-pommes-de-terre-chou', 'dal-makhani-lentilles-haricots-beurre', 'korma-poulet-amande-yaourt', 'kheer-riz-au-lait-amandes-raisins', 'houmous-maison', 'sabich-pain-aubergine-oeuf-houmous');

delete from public.recipe_steps st using public.recipes r
where r.id = st.recipe_id and r.household_id is null and r.slug in ('canard-braise-soja-gingembre-pak-choi', 'dan-dan-nouilles-porc-pimente-cacahuete', 'dorayaki-crepes-epaisses-haricots-rouges', 'gyudon-boeuf-oignons', 'hong-shao-rou-porc-braise-rouge', 'hui-guo-rou-porc-deux-fois-cuit-poireau', 'katsudon-porc-pane-oeuf-riz', 'nikujaga-boeuf-pommes-de-terre', 'poulet-kung-pao-cacahuetes-piment', 'san-bei-ji-poulet-trois-tasses-basilic', 'gamjatang-porc-pommes-de-terre-chou', 'dal-makhani-lentilles-haricots-beurre', 'korma-poulet-amande-yaourt', 'kheer-riz-au-lait-amandes-raisins', 'houmous-maison', 'sabich-pain-aubergine-oeuf-houmous');

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('canard-braise-soja-gingembre-pak-choi', 'canard-cuisse', 1000, 'g', false, '4 cuisses', 0),
  ('canard-braise-soja-gingembre-pak-choi', 'sauce-soja', 5, 'tbsp', false, null, 1),
  ('canard-braise-soja-gingembre-pak-choi', 'sucre-roux', 30, 'g', false, null, 2),
  ('canard-braise-soja-gingembre-pak-choi', 'gingembre', 30, 'g', false, null, 3),
  ('canard-braise-soja-gingembre-pak-choi', 'ail', 4, 'piece', false, null, 4),
  ('canard-braise-soja-gingembre-pak-choi', 'anis-etoile', 2, 'g', false, 'deux étoiles', 5),
  ('canard-braise-soja-gingembre-pak-choi', 'cannelle', 1, 'g', false, 'ou un petit bâton', 6),
  ('canard-braise-soja-gingembre-pak-choi', 'orange', 1, 'piece', false, 'le zeste et le jus', 7),
  ('canard-braise-soja-gingembre-pak-choi', 'eau', 500, 'ml', false, null, 8),
  ('canard-braise-soja-gingembre-pak-choi', 'riz', 280, 'g', false, null, 9),
  ('canard-braise-soja-gingembre-pak-choi', 'pak-choi', 400, 'g', false, null, 10),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'nouilles-oeufs', 320, 'g', false, null, 0),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'porc', 400, 'g', false, 'haché', 1),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'tahin', 60, 'g', false, null, 2),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'sauce-soja', 5, 'tbsp', false, null, 3),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'vinaigre', 2, 'tbsp', false, null, 4),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'huile-sesame', 1, 'tbsp', false, null, 5),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'piment', 3, 'g', false, null, 6),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'poivre-sichuan', 2, 'g', false, 'grillé et moulu', 7),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'sucre', 10, 'g', false, null, 8),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'ail', 3, 'piece', false, null, 9),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'gingembre', 10, 'g', false, null, 10),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'pak-choi', 300, 'g', false, null, 11),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'huile-tournesol', 2, 'tbsp', false, null, 12),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 'cacahuete-grillee', 30, 'g', false, null, 13),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'farine', 150, 'g', false, null, 0),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'oeuf', 3, 'piece', false, null, 1),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'sucre', 190, 'g', false, 'dont 120 g pour l''anko', 2),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'miel', 30, 'g', false, null, 3),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'levure-chimique', 5, 'g', false, null, 4),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'eau', 1060, 'ml', false, 'dont 1 l pour les azukis', 5),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'huile-tournesol', 1, 'tbsp', false, null, 6),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'haricot-azuki', 150, 'g', false, 'secs', 7),
  ('dorayaki-crepes-epaisses-haricots-rouges', 'sel', 1, 'g', false, null, 8),
  ('gyudon-boeuf-oignons', 'boeuf-rumsteck', 500, 'g', false, 'émincé très finement', 0),
  ('gyudon-boeuf-oignons', 'oignon', 2, 'piece', false, null, 1),
  ('gyudon-boeuf-oignons', 'sauce-soja', 4, 'tbsp', false, null, 2),
  ('gyudon-boeuf-oignons', 'mirin', 45, 'g', false, null, 3),
  ('gyudon-boeuf-oignons', 'sake', 50, 'ml', false, null, 4),
  ('gyudon-boeuf-oignons', 'sucre', 10, 'g', false, null, 5),
  ('gyudon-boeuf-oignons', 'dashi', 4, 'g', false, 'en poudre', 6),
  ('gyudon-boeuf-oignons', 'eau', 200, 'ml', false, null, 7),
  ('gyudon-boeuf-oignons', 'gingembre', 10, 'g', false, null, 8),
  ('gyudon-boeuf-oignons', 'riz-rond', 320, 'g', false, null, 9),
  ('gyudon-boeuf-oignons', 'oeuf', 4, 'piece', true, null, 10),
  ('gyudon-boeuf-oignons', 'graine-sesame', 5, 'g', true, null, 11),
  ('hong-shao-rou-porc-braise-rouge', 'porc-poitrine', 600, 'g', false, 'en cubes', 0),
  ('hong-shao-rou-porc-braise-rouge', 'sucre-roux', 40, 'g', false, null, 1),
  ('hong-shao-rou-porc-braise-rouge', 'sauce-soja', 5, 'tbsp', false, null, 2),
  ('hong-shao-rou-porc-braise-rouge', 'vin-shaoxing', 100, 'g', false, null, 3),
  ('hong-shao-rou-porc-braise-rouge', 'gingembre', 25, 'g', false, null, 4),
  ('hong-shao-rou-porc-braise-rouge', 'anis-etoile', 2, 'g', false, 'deux étoiles', 5),
  ('hong-shao-rou-porc-braise-rouge', 'cannelle', 1, 'g', false, 'ou un petit bâton', 6),
  ('hong-shao-rou-porc-braise-rouge', 'ail', 4, 'piece', false, null, 7),
  ('hong-shao-rou-porc-braise-rouge', 'eau', 500, 'ml', false, null, 8),
  ('hong-shao-rou-porc-braise-rouge', 'huile-tournesol', 1, 'tbsp', false, null, 9),
  ('hong-shao-rou-porc-braise-rouge', 'riz', 240, 'g', false, null, 10),
  ('hong-shao-rou-porc-braise-rouge', 'pak-choi', 400, 'g', false, null, 11),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'porc-epaule', 700, 'g', false, 'en un morceau', 0),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'poireau', 2, 'piece', false, null, 1),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'poivron', 2, 'piece', false, null, 2),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'ail', 3, 'piece', false, null, 3),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'gingembre', 15, 'g', false, null, 4),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'doubanjiang', 40, 'g', false, null, 5),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'sauce-soja', 1, 'tbsp', false, null, 6),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'sucre', 10, 'g', false, null, 7),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'huile-tournesol', 2, 'tbsp', false, null, 8),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 'riz', 280, 'g', false, null, 9),
  ('katsudon-porc-pane-oeuf-riz', 'porc', 600, 'g', false, 'côtes désossées, quatre tranches', 0),
  ('katsudon-porc-pane-oeuf-riz', 'farine', 40, 'g', false, null, 1),
  ('katsudon-porc-pane-oeuf-riz', 'oeuf', 5, 'piece', false, null, 2),
  ('katsudon-porc-pane-oeuf-riz', 'panko', 80, 'g', false, null, 3),
  ('katsudon-porc-pane-oeuf-riz', 'huile-tournesol', 2, 'tbsp', false, null, 4),
  ('katsudon-porc-pane-oeuf-riz', 'oignon', 2, 'piece', false, null, 5),
  ('katsudon-porc-pane-oeuf-riz', 'dashi', 4, 'g', false, 'en poudre', 6),
  ('katsudon-porc-pane-oeuf-riz', 'eau', 300, 'ml', false, null, 7),
  ('katsudon-porc-pane-oeuf-riz', 'sauce-soja', 4, 'tbsp', false, null, 8),
  ('katsudon-porc-pane-oeuf-riz', 'mirin', 45, 'g', false, null, 9),
  ('katsudon-porc-pane-oeuf-riz', 'sucre', 10, 'g', false, null, 10),
  ('katsudon-porc-pane-oeuf-riz', 'riz-rond', 240, 'g', false, null, 11),
  ('katsudon-porc-pane-oeuf-riz', 'ciboulette', 10, 'g', false, null, 12),
  ('nikujaga-boeuf-pommes-de-terre', 'boeuf-rumsteck', 400, 'g', false, 'en tranches très fines', 0),
  ('nikujaga-boeuf-pommes-de-terre', 'pomme-de-terre', 700, 'g', false, null, 1),
  ('nikujaga-boeuf-pommes-de-terre', 'carotte', 2, 'piece', false, null, 2),
  ('nikujaga-boeuf-pommes-de-terre', 'oignon', 2, 'piece', false, null, 3),
  ('nikujaga-boeuf-pommes-de-terre', 'haricot-vert', 150, 'g', false, null, 4),
  ('nikujaga-boeuf-pommes-de-terre', 'dashi', 5, 'g', false, 'en poudre', 5),
  ('nikujaga-boeuf-pommes-de-terre', 'eau', 500, 'ml', false, null, 6),
  ('nikujaga-boeuf-pommes-de-terre', 'sauce-soja', 5, 'tbsp', false, null, 7),
  ('nikujaga-boeuf-pommes-de-terre', 'mirin', 45, 'g', false, null, 8),
  ('nikujaga-boeuf-pommes-de-terre', 'sake', 50, 'ml', false, null, 9),
  ('nikujaga-boeuf-pommes-de-terre', 'sucre', 15, 'g', false, null, 10),
  ('nikujaga-boeuf-pommes-de-terre', 'huile-tournesol', 1, 'tbsp', false, null, 11),
  ('nikujaga-boeuf-pommes-de-terre', 'riz-rond', 250, 'g', false, null, 12),
  ('poulet-kung-pao-cacahuetes-piment', 'poulet-filet', 650, 'g', false, null, 0),
  ('poulet-kung-pao-cacahuetes-piment', 'fecule-mais', 20, 'g', false, null, 1),
  ('poulet-kung-pao-cacahuetes-piment', 'sauce-soja', 4, 'tbsp', false, null, 2),
  ('poulet-kung-pao-cacahuetes-piment', 'vinaigre', 2, 'tbsp', false, null, 3),
  ('poulet-kung-pao-cacahuetes-piment', 'sucre', 15, 'g', false, null, 4),
  ('poulet-kung-pao-cacahuetes-piment', 'cacahuete-grillee', 70, 'g', false, null, 5),
  ('poulet-kung-pao-cacahuetes-piment', 'piment', 3, 'g', false, null, 6),
  ('poulet-kung-pao-cacahuetes-piment', 'poivre-sichuan', 2, 'g', false, null, 7),
  ('poulet-kung-pao-cacahuetes-piment', 'ail', 3, 'piece', false, null, 8),
  ('poulet-kung-pao-cacahuetes-piment', 'gingembre', 15, 'g', false, null, 9),
  ('poulet-kung-pao-cacahuetes-piment', 'ciboulette', 15, 'g', false, null, 10),
  ('poulet-kung-pao-cacahuetes-piment', 'huile-tournesol', 3, 'tbsp', false, null, 11),
  ('poulet-kung-pao-cacahuetes-piment', 'riz', 280, 'g', false, null, 12),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'poulet-haut-cuisse', 750, 'g', false, 'désossés', 0),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'huile-sesame', 3, 'tbsp', false, null, 1),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'sauce-soja', 4, 'tbsp', false, null, 2),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'vin-shaoxing', 100, 'g', false, null, 3),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'sucre-roux', 15, 'g', false, null, 4),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'ail', 10, 'piece', false, null, 5),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'gingembre', 40, 'g', false, null, 6),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'piment', 2, 'g', false, null, 7),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'basilic', 30, 'g', false, null, 8),
  ('san-bei-ji-poulet-trois-tasses-basilic', 'riz', 280, 'g', false, null, 9),
  ('gamjatang-porc-pommes-de-terre-chou', 'porc-epaule', 900, 'g', false, 'en gros morceaux', 0),
  ('gamjatang-porc-pommes-de-terre-chou', 'eau', 1800, 'ml', false, null, 1),
  ('gamjatang-porc-pommes-de-terre-chou', 'pomme-de-terre', 700, 'g', false, null, 2),
  ('gamjatang-porc-pommes-de-terre-chou', 'chou-chinois', 400, 'g', false, null, 3),
  ('gamjatang-porc-pommes-de-terre-chou', 'oignon', 1, 'piece', false, null, 4),
  ('gamjatang-porc-pommes-de-terre-chou', 'ail', 6, 'piece', false, null, 5),
  ('gamjatang-porc-pommes-de-terre-chou', 'gingembre', 15, 'g', false, null, 6),
  ('gamjatang-porc-pommes-de-terre-chou', 'gochujang', 40, 'g', false, null, 7),
  ('gamjatang-porc-pommes-de-terre-chou', 'doenjang', 30, 'g', false, null, 8),
  ('gamjatang-porc-pommes-de-terre-chou', 'piment', 2, 'g', false, null, 9),
  ('gamjatang-porc-pommes-de-terre-chou', 'sauce-soja', 2, 'tbsp', false, null, 10),
  ('gamjatang-porc-pommes-de-terre-chou', 'graine-sesame', 15, 'g', false, null, 11),
  ('gamjatang-porc-pommes-de-terre-chou', 'ciboulette', 10, 'g', false, null, 12),
  ('dal-makhani-lentilles-haricots-beurre', 'lentille-urad', 250, 'g', false, 'entières', 0),
  ('dal-makhani-lentilles-haricots-beurre', 'haricot-rouge', 400, 'g', false, 'égouttés', 1),
  ('dal-makhani-lentilles-haricots-beurre', 'beurre', 50, 'g', false, null, 2),
  ('dal-makhani-lentilles-haricots-beurre', 'oignon', 1, 'piece', false, null, 3),
  ('dal-makhani-lentilles-haricots-beurre', 'ail', 4, 'piece', false, null, 4),
  ('dal-makhani-lentilles-haricots-beurre', 'gingembre', 20, 'g', false, null, 5),
  ('dal-makhani-lentilles-haricots-beurre', 'tomate-concassee', 400, 'g', false, null, 6),
  ('dal-makhani-lentilles-haricots-beurre', 'cumin', 3, 'g', false, null, 7),
  ('dal-makhani-lentilles-haricots-beurre', 'curry', 5, 'g', false, null, 8),
  ('dal-makhani-lentilles-haricots-beurre', 'piment', 1, 'g', false, null, 9),
  ('dal-makhani-lentilles-haricots-beurre', 'creme', 100, 'ml', false, null, 10),
  ('dal-makhani-lentilles-haricots-beurre', 'eau', 1200, 'ml', false, null, 11),
  ('dal-makhani-lentilles-haricots-beurre', 'riz-basmati', 240, 'g', false, null, 12),
  ('korma-poulet-amande-yaourt', 'poulet-haut-cuisse', 700, 'g', false, 'désossés', 0),
  ('korma-poulet-amande-yaourt', 'yaourt', 2, 'piece', false, null, 1),
  ('korma-poulet-amande-yaourt', 'noix-cajou', 50, 'g', false, null, 2),
  ('korma-poulet-amande-yaourt', 'oignon', 2, 'piece', false, null, 3),
  ('korma-poulet-amande-yaourt', 'ail', 3, 'piece', false, null, 4),
  ('korma-poulet-amande-yaourt', 'gingembre', 15, 'g', false, null, 5),
  ('korma-poulet-amande-yaourt', 'cannelle', 2, 'g', false, null, 6),
  ('korma-poulet-amande-yaourt', 'curry', 4, 'g', false, null, 7),
  ('korma-poulet-amande-yaourt', 'curcuma', 1, 'g', false, null, 8),
  ('korma-poulet-amande-yaourt', 'beurre', 30, 'g', false, null, 9),
  ('korma-poulet-amande-yaourt', 'creme', 100, 'ml', false, null, 10),
  ('korma-poulet-amande-yaourt', 'eau', 200, 'ml', false, null, 11),
  ('korma-poulet-amande-yaourt', 'riz-basmati', 280, 'g', false, null, 12),
  ('kheer-riz-au-lait-amandes-raisins', 'riz-basmati', 80, 'g', false, null, 0),
  ('kheer-riz-au-lait-amandes-raisins', 'lait', 1200, 'ml', false, null, 1),
  ('kheer-riz-au-lait-amandes-raisins', 'sucre', 80, 'g', false, null, 2),
  ('kheer-riz-au-lait-amandes-raisins', 'cardamome', 1, 'g', false, 'en poudre', 3),
  ('kheer-riz-au-lait-amandes-raisins', 'amande', 40, 'g', false, 'effilées', 4),
  ('kheer-riz-au-lait-amandes-raisins', 'raisin-sec', 40, 'g', false, null, 5),
  ('kheer-riz-au-lait-amandes-raisins', 'beurre', 10, 'g', false, null, 6),
  ('houmous-maison', 'pois-chiche', 400, 'g', false, 'égouttés · en sec : env. 160 g, trempés 12 h puis cuits 1 h 30', 0),
  ('houmous-maison', 'tahin', 60, 'g', false, null, 1),
  ('houmous-maison', 'jus-citron', 3, 'tbsp', false, null, 2),
  ('houmous-maison', 'ail', 1, 'piece', false, null, 3),
  ('houmous-maison', 'huile-olive', 2, 'tbsp', false, null, 4),
  ('houmous-maison', 'cumin', 1, 'g', false, null, 5),
  ('houmous-maison', 'eau', 4, 'tbsp', false, 'glacée', 6),
  ('houmous-maison', 'sel', null, null, true, null, 7),
  ('sabich-pain-aubergine-oeuf-houmous', 'aubergine', 2, 'piece', false, null, 0),
  ('sabich-pain-aubergine-oeuf-houmous', 'oeuf', 6, 'piece', false, null, 1),
  ('sabich-pain-aubergine-oeuf-houmous', 'pois-chiche', 400, 'g', false, 'égouttés', 2),
  ('sabich-pain-aubergine-oeuf-houmous', 'jus-citron', 3, 'tbsp', false, null, 3),
  ('sabich-pain-aubergine-oeuf-houmous', 'ail', 1, 'piece', false, null, 4),
  ('sabich-pain-aubergine-oeuf-houmous', 'tahin', 40, 'g', false, null, 5),
  ('sabich-pain-aubergine-oeuf-houmous', 'huile-olive', 4, 'tbsp', false, null, 6),
  ('sabich-pain-aubergine-oeuf-houmous', 'pain', 300, 'g', false, null, 7),
  ('sabich-pain-aubergine-oeuf-houmous', 'tomate', 2, 'piece', false, null, 8),
  ('sabich-pain-aubergine-oeuf-houmous', 'concombre', 1, 'piece', false, null, 9),
  ('sabich-pain-aubergine-oeuf-houmous', 'persil', 15, 'g', false, null, 10)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe and r.household_id is null
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('canard-braise-soja-gingembre-pak-choi', 1, 'Dorer les cuisses côté peau à sec dans une cocotte, 10 minutes, jusqu''à ce que la graisse fonde, puis jeter la plus grande partie de la graisse.'),
  ('canard-braise-soja-gingembre-pak-choi', 2, 'Ajouter la sauce soja, le sucre, le gingembre en tranches, l''ail, l''anis étoilé, la cannelle, le zeste et le jus d''orange et l''eau.'),
  ('canard-braise-soja-gingembre-pak-choi', 3, 'Couvrir et mijoter 1 heure 20 à feu doux, en retournant les cuisses à mi-cuisson.'),
  ('canard-braise-soja-gingembre-pak-choi', 4, 'Retirer les cuisses et faire réduire la sauce 8 minutes, jusqu''à ce qu''elle soit sirupeuse ; cuire le riz et le pak choï 4 minutes à la vapeur.'),
  ('canard-braise-soja-gingembre-pak-choi', 5, 'Napper les cuisses de sauce et servir avec le riz et le pak choï.'),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 1, 'Faire dorer le porc dans l''huile, 8 minutes, en l''émiettant, avec l''ail, le gingembre et une cuillerée de sauce soja, jusqu''à ce qu''il soit croustillant.'),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 2, 'Mélanger le tahin, le reste de sauce soja, le vinaigre, l''huile de sésame, le piment, le poivre du Sichuan et le sucre avec un peu d''eau chaude, jusqu''à une sauce lisse.'),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 3, 'Cuire les nouilles selon le paquet, en ajoutant le pak choï pour les 2 dernières minutes.'),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 4, 'Répartir la sauce au fond des bols, puis les nouilles et le pak choï égouttés.'),
  ('dan-dan-nouilles-porc-pimente-cacahuete', 5, 'Garnir de porc et de cacahuètes concassées, et mélanger à table.'),
  ('dorayaki-crepes-epaisses-haricots-rouges', 1, 'Cuire les azukis dans l''eau 1 heure à frémissement, jusqu''à ce qu''ils s''écrasent entre les doigts, en ajoutant de l''eau s''ils se découvrent, puis les égoutter.'),
  ('dorayaki-crepes-epaisses-haricots-rouges', 2, 'Les remettre dans la casserole avec le sucre de l''anko et le sel, et cuire 10 minutes à feu doux en écrasant et en remuant, jusqu''à une pâte épaisse qui se tient ; laisser refroidir.'),
  ('dorayaki-crepes-epaisses-haricots-rouges', 3, 'Fouetter les œufs avec le reste du sucre et le miel jusqu''à ce que le mélange blanchisse, puis ajouter la farine, la levure et le reste d''eau, et laisser reposer 15 minutes.'),
  ('dorayaki-crepes-epaisses-haricots-rouges', 4, 'Essuyer une poêle à peine huilée et y cuire de petites louches de pâte, 2 minutes, jusqu''à ce que des bulles apparaissent, puis 1 minute de l''autre côté.'),
  ('dorayaki-crepes-epaisses-haricots-rouges', 5, 'Coller les pancakes deux par deux avec une couche d''anko.'),
  ('gyudon-boeuf-oignons', 1, 'Cuire le riz selon le paquet.'),
  ('gyudon-boeuf-oignons', 2, 'Porter l''eau, le dashi, la sauce soja, le mirin, le saké, le sucre et le gingembre râpé à frémissement dans une sauteuse.'),
  ('gyudon-boeuf-oignons', 3, 'Ajouter les oignons émincés et cuire 8 minutes, jusqu''à ce qu''ils soient tendres.'),
  ('gyudon-boeuf-oignons', 4, 'Ajouter le bœuf en l''étalant bien et cuire 3 minutes à feu moyen, jusqu''à ce qu''il ne soit plus rose.'),
  ('gyudon-boeuf-oignons', 5, 'Répartir le riz dans des bols, couvrir de bœuf et d''oignons avec un peu de jus, et ajouter un œuf poché ou mollet si on aime.'),
  ('hong-shao-rou-porc-braise-rouge', 1, 'Blanchir le porc 3 minutes à l''eau bouillante, l''égoutter et le sécher.'),
  ('hong-shao-rou-porc-braise-rouge', 2, 'Faire fondre le sucre dans l''huile à feu moyen, 3 minutes, jusqu''à un caramel ambré, puis ajouter le porc et l''enrober 3 minutes.'),
  ('hong-shao-rou-porc-braise-rouge', 3, 'Ajouter la sauce soja, le vin, le gingembre en tranches, l''ail, l''anis étoilé, la cannelle et l''eau, couvrir et mijoter 1 heure 20 à feu doux.'),
  ('hong-shao-rou-porc-braise-rouge', 4, 'Découvrir et laisser réduire 10 minutes à feu vif en remuant, jusqu''à ce que la sauce enrobe la viande ; cuire le riz et le pak choï 4 minutes à la vapeur.'),
  ('hong-shao-rou-porc-braise-rouge', 5, 'Servir le porc avec le riz et le pak choï.'),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 1, 'Pocher le porc 30 minutes à frémissement avec le gingembre, puis le laisser refroidir et le couper en tranches très fines.'),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 2, 'Cuire le riz ; couper le poireau en tronçons obliques et le poivron en morceaux.'),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 3, 'Saisir les tranches de porc dans l''huile très chaude, 4 minutes, jusqu''à ce qu''elles soient dorées et se recroquevillent.'),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 4, 'Ajouter l''ail et le doubanjiang et remuer 1 minute, jusqu''à ce que l''huile rougisse, puis la sauce soja, le sucre, le poireau et le poivron, et faire sauter 3 minutes, jusqu''à ce qu''ils soient brillants mais croquants.'),
  ('hui-guo-rou-porc-deux-fois-cuit-poireau', 5, 'Servir avec le riz.'),
  ('katsudon-porc-pane-oeuf-riz', 1, 'Cuire le riz selon le paquet.'),
  ('katsudon-porc-pane-oeuf-riz', 2, 'Aplatir les côtes, les saler, puis les passer dans la farine, dans deux œufs battus et dans le panko ; les dorer dans l''huile bien chaude, 4 minutes de chaque côté, jusqu''à ce qu''elles soient dorées, et les couper en lanières.'),
  ('katsudon-porc-pane-oeuf-riz', 3, 'Mijoter les oignons émincés dans l''eau avec le dashi, la sauce soja, le mirin et le sucre, 6 minutes, jusqu''à ce qu''ils soient tendres.'),
  ('katsudon-porc-pane-oeuf-riz', 4, 'Poser le porc sur les oignons, verser dessus le reste des œufs à peine battus, couvrir et cuire 2 minutes, jusqu''à ce qu''ils soient tout juste pris.'),
  ('katsudon-porc-pane-oeuf-riz', 5, 'Glisser sur le riz chaud et parsemer de ciboulette.'),
  ('nikujaga-boeuf-pommes-de-terre', 1, 'Cuire le riz selon le paquet.'),
  ('nikujaga-boeuf-pommes-de-terre', 2, 'Faire revenir le bœuf dans l''huile, 2 minutes, puis les oignons en quartiers, 2 minutes.'),
  ('nikujaga-boeuf-pommes-de-terre', 3, 'Ajouter les pommes de terre et les carottes en gros morceaux, l''eau, le dashi, le saké, le mirin, la sauce soja et le sucre.'),
  ('nikujaga-boeuf-pommes-de-terre', 4, 'Couvrir d''un couvercle posé directement sur les légumes et mijoter 25 minutes, jusqu''à ce que les pommes de terre soient tendres et brunies par le jus.'),
  ('nikujaga-boeuf-pommes-de-terre', 5, 'Ajouter les haricots verts coupés en deux, cuire 5 minutes et servir avec le riz.'),
  ('poulet-kung-pao-cacahuetes-piment', 1, 'Couper le poulet en dés et le mariner avec la moitié de la fécule et une partie de la sauce soja, 15 minutes ; cuire le riz.'),
  ('poulet-kung-pao-cacahuetes-piment', 2, 'Mélanger le reste de sauce soja, le vinaigre, le sucre, le reste de fécule et un peu d''eau.'),
  ('poulet-kung-pao-cacahuetes-piment', 3, 'Saisir le poulet dans l''huile très chaude, 5 minutes, jusqu''à ce qu''il soit doré, puis le réserver.'),
  ('poulet-kung-pao-cacahuetes-piment', 4, 'Faire sauter les piments, le poivre du Sichuan, l''ail et le gingembre, 30 secondes, puis remettre le poulet, verser la sauce et cuire 1 minute, jusqu''à ce qu''elle soit brillante.'),
  ('poulet-kung-pao-cacahuetes-piment', 5, 'Ajouter les cacahuètes et la ciboulette et servir aussitôt avec le riz.'),
  ('san-bei-ji-poulet-trois-tasses-basilic', 1, 'Faire dorer le gingembre en tranches et les gousses d''ail entières dans l''huile de sésame à feu moyen, 4 minutes, jusqu''à ce qu''ils soient dorés et parfumés.'),
  ('san-bei-ji-poulet-trois-tasses-basilic', 2, 'Ajouter le poulet en morceaux et le faire dorer 6 minutes.'),
  ('san-bei-ji-poulet-trois-tasses-basilic', 3, 'Ajouter la sauce soja, le vin, le sucre et le piment, couvrir et mijoter 15 minutes ; cuire le riz.'),
  ('san-bei-ji-poulet-trois-tasses-basilic', 4, 'Découvrir et laisser réduire 5 minutes à feu vif, jusqu''à ce que la sauce soit sirupeuse et colle au poulet.'),
  ('san-bei-ji-poulet-trois-tasses-basilic', 5, 'Hors du feu, ajouter le basilic, mélanger jusqu''à ce qu''il flétrisse et servir avec le riz.'),
  ('gamjatang-porc-pommes-de-terre-chou', 1, 'Blanchir le porc 5 minutes à l''eau bouillante et le rincer.'),
  ('gamjatang-porc-pommes-de-terre-chou', 2, 'Le cuire dans l''eau avec l''oignon, le gingembre et la moitié de l''ail, 1 heure à frémissement.'),
  ('gamjatang-porc-pommes-de-terre-chou', 3, 'Délayer le gochujang, le doenjang, le piment, la sauce soja et le reste d''ail pilé avec une louche de bouillon et verser dans la cocotte.'),
  ('gamjatang-porc-pommes-de-terre-chou', 4, 'Ajouter les pommes de terre pelées et mijoter 35 minutes, puis le chou en gros morceaux, 15 minutes, jusqu''à ce que la viande se détache et que les pommes de terre soient tendres.'),
  ('gamjatang-porc-pommes-de-terre-chou', 5, 'Servir parsemé de graines de sésame écrasées et de ciboulette.'),
  ('dal-makhani-lentilles-haricots-beurre', 1, 'Faire tremper les lentilles une nuit dans l''eau froide, les égoutter et les cuire dans l''eau salée 1 heure, jusqu''à ce qu''elles s''écrasent sous la cuillère.'),
  ('dal-makhani-lentilles-haricots-beurre', 2, 'Faire fondre l''oignon haché dans la moitié du beurre, 8 minutes, puis l''ail, le gingembre et les épices, 1 minute, et la tomate, 10 minutes.'),
  ('dal-makhani-lentilles-haricots-beurre', 3, 'Ajouter les lentilles avec leur eau et les haricots, écraser une partie à la cuillère et mijoter 40 minutes à feu doux, en remuant souvent, jusqu''à une texture crémeuse ; cuire le riz.'),
  ('dal-makhani-lentilles-haricots-beurre', 4, 'Ajouter le reste du beurre et la crème, et cuire 3 minutes.'),
  ('dal-makhani-lentilles-haricots-beurre', 5, 'Servir avec le riz.'),
  ('korma-poulet-amande-yaourt', 1, 'Faire tremper les noix de cajou 15 minutes dans un peu d''eau chaude, puis les mixer avec cette eau en une crème lisse ; faire fondre doucement les oignons émincés dans le beurre, 12 minutes, sans les colorer.'),
  ('korma-poulet-amande-yaourt', 2, 'Ajouter l''ail, le gingembre et les épices, 1 minute, puis le poulet en morceaux, et le faire revenir 5 minutes.'),
  ('korma-poulet-amande-yaourt', 3, 'Ajouter le yaourt, la crème de cajou et le reste d''eau, couvrir et mijoter 20 minutes.'),
  ('korma-poulet-amande-yaourt', 4, 'Ajouter la crème et cuire 5 minutes à découvert, jusqu''à une sauce nappante ; cuire le riz.'),
  ('korma-poulet-amande-yaourt', 5, 'Servir avec le riz.'),
  ('kheer-riz-au-lait-amandes-raisins', 1, 'Rincer le riz et le laisser tremper 20 minutes.'),
  ('kheer-riz-au-lait-amandes-raisins', 2, 'Porter le lait à ébullition, ajouter le riz égoutté et cuire 45 minutes à feu très doux, en remuant souvent et en raclant le fond, jusqu''à ce que le lait ait réduit d''un tiers.'),
  ('kheer-riz-au-lait-amandes-raisins', 3, 'Ajouter le sucre, la cardamome et les raisins et cuire 10 minutes, jusqu''à une texture crémeuse.'),
  ('kheer-riz-au-lait-amandes-raisins', 4, 'Dorer les amandes dans le beurre, 2 minutes.'),
  ('kheer-riz-au-lait-amandes-raisins', 5, 'Servir tiède ou froid, parsemé d''amandes.'),
  ('houmous-maison', 1, 'Mixer le tahin avec le jus de citron et l''ail, 1 minute, jusqu''à ce que le mélange blanchisse et épaississe.'),
  ('houmous-maison', 2, 'Ajouter les pois chiches, le cumin et la moitié de l''eau glacée, et mixer 3 minutes, en raclant les parois.'),
  ('houmous-maison', 3, 'Ajouter le reste d''eau petit à petit en mixant encore 1 minute, jusqu''à ce que le houmous soit lisse et crémeux.'),
  ('houmous-maison', 4, 'Saler, servir dans une assiette creuse et arroser d''huile d''olive.'),
  ('sabich-pain-aubergine-oeuf-houmous', 1, 'Préchauffer le four à 220 °C ; couper les aubergines en tranches, les badigeonner d''une partie de l''huile et les rôtir 25 minutes, jusqu''à ce qu''elles soient fondantes et dorées.'),
  ('sabich-pain-aubergine-oeuf-houmous', 2, 'Cuire les œufs 10 minutes, les refroidir, les écaler et les trancher.'),
  ('sabich-pain-aubergine-oeuf-houmous', 3, 'Mixer les pois chiches avec le tahin, l''ail, la plus grande partie du jus de citron, le reste d''huile, du sel et un peu d''eau, jusqu''à un houmous lisse.'),
  ('sabich-pain-aubergine-oeuf-houmous', 4, 'Couper les tomates et le concombre en petits dés avec le persil et le reste du jus de citron.'),
  ('sabich-pain-aubergine-oeuf-houmous', 5, 'Ouvrir le pain, tartiner de houmous et garnir d''aubergines, d''œufs et de salade.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe and r.household_id is null;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.household_id is null and r.slug in ('canard-braise-soja-gingembre-pak-choi', 'dan-dan-nouilles-porc-pimente-cacahuete', 'dorayaki-crepes-epaisses-haricots-rouges', 'gyudon-boeuf-oignons', 'hong-shao-rou-porc-braise-rouge', 'hui-guo-rou-porc-deux-fois-cuit-poireau', 'katsudon-porc-pane-oeuf-riz', 'nikujaga-boeuf-pommes-de-terre', 'poulet-kung-pao-cacahuetes-piment', 'san-bei-ji-poulet-trois-tasses-basilic', 'gamjatang-porc-pommes-de-terre-chou', 'dal-makhani-lentilles-haricots-beurre', 'korma-poulet-amande-yaourt', 'kheer-riz-au-lait-amandes-raisins', 'houmous-maison', 'sabich-pain-aubergine-oeuf-houmous')) <> 182
    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id
      where r.household_id is null and r.slug in ('canard-braise-soja-gingembre-pak-choi', 'dan-dan-nouilles-porc-pimente-cacahuete', 'dorayaki-crepes-epaisses-haricots-rouges', 'gyudon-boeuf-oignons', 'hong-shao-rou-porc-braise-rouge', 'hui-guo-rou-porc-deux-fois-cuit-poireau', 'katsudon-porc-pane-oeuf-riz', 'nikujaga-boeuf-pommes-de-terre', 'poulet-kung-pao-cacahuetes-piment', 'san-bei-ji-poulet-trois-tasses-basilic', 'gamjatang-porc-pommes-de-terre-chou', 'dal-makhani-lentilles-haricots-beurre', 'korma-poulet-amande-yaourt', 'kheer-riz-au-lait-amandes-raisins', 'houmous-maison', 'sabich-pain-aubergine-oeuf-houmous')) <> 79 then
    raise exception 'Lignes manquantes dans la correction de recettes.';
  end if;
end;
$$;
