-- 0157 — Recettes remises dans leur version d'origine : Mexique, Tex-Mex et Amérique latine.
-- Fichier GÉNÉRÉ par scripts/generate-recipes-fix2.py depuis scripts/data/recipes-fix2.py.
-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite
-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.
-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.
-- 14 recettes, 168 lignes d'ingrédients, 70 étapes, 16 nouveaux ingrédients.

-- Nouveaux ingrédients du référentiel.
insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
select v.slug, v.name, v.category, v.dimension::public.dimension, v.density::numeric, v.piece::numeric, true
from (values
  ('chipotle-adobo', 'Piments chipotle en adobo', 'epicerie_salee', 'mass', null, null),
  ('piment-guajillo', 'Piment guajillo séché', 'epices_herbes', 'mass', null, null),
  ('piment-ancho', 'Piment ancho séché', 'epices_herbes', 'mass', null, null),
  ('piloncillo', 'Piloncillo (sucre de canne brut)', 'epicerie_sucree', 'mass', null, null),
  ('piment-poblano', 'Piment poblano', 'legumes', 'mass', null, null),
  ('tomatille', 'Tomatilles', 'legumes', 'mass', null, null),
  ('pate-achiote', 'Pâte d''achiote (recado rojo)', 'condiments', 'mass', null, null),
  ('queso-oaxaca', 'Fromage d''Oaxaca (quesillo)', 'fromages', 'mass', null, null),
  ('queso-fresco', 'Queso fresco', 'fromages', 'mass', null, null),
  ('mais-pozole', 'Maïs pozolero (hominy)', 'feculents', 'mass', null, null),
  ('masa-harina', 'Masa harina (farine de maïs nixtamalisé)', 'feculents', 'mass', null, null),
  ('tortilla-mais', 'Tortillas de maïs', 'feculents', 'mass', null, null),
  ('salsa-lizano', 'Salsa Lizano', 'condiments', 'mass', null, null),
  ('boeuf-carne-seca', 'Carne seca (bœuf séché salé)', 'viandes', 'mass', null, null),
  ('clou-girofle', 'Clou de girofle', 'epices_herbes', 'mass', null, null),
  ('origan', 'Origan séché', 'epices_herbes', 'mass', null, null)
) as v(slug, name, category, dimension, density, piece);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('chipotle en adobo', 'chipotle-adobo'),
  ('chipotles en adobo', 'chipotle-adobo'),
  ('piment chipotle', 'chipotle-adobo'),
  ('piments chipotle', 'chipotle-adobo'),
  ('chipotle', 'chipotle-adobo'),
  ('chiles chipotles adobados', 'chipotle-adobo'),
  ('piment guajillo', 'piment-guajillo'),
  ('piments guajillo', 'piment-guajillo'),
  ('chile guajillo', 'piment-guajillo'),
  ('chiles guajillo', 'piment-guajillo'),
  ('guajillo', 'piment-guajillo'),
  ('piment ancho', 'piment-ancho'),
  ('piments ancho', 'piment-ancho'),
  ('chile ancho', 'piment-ancho'),
  ('chiles anchos', 'piment-ancho'),
  ('ancho', 'piment-ancho'),
  ('piloncillo', 'piloncillo'),
  ('panela', 'piloncillo'),
  ('sucre piloncillo', 'piloncillo'),
  ('sucre de canne brut', 'piloncillo'),
  ('piment poblano', 'piment-poblano'),
  ('piments poblanos', 'piment-poblano'),
  ('poblano', 'piment-poblano'),
  ('poblanos', 'piment-poblano'),
  ('chile poblano', 'piment-poblano'),
  ('chiles poblanos', 'piment-poblano'),
  ('tomatille', 'tomatille'),
  ('tomatilles', 'tomatille'),
  ('tomatillo', 'tomatille'),
  ('tomatillos', 'tomatille'),
  ('tomate verte du mexique', 'tomatille'),
  ('pate d achiote', 'pate-achiote'),
  ('achiote', 'pate-achiote'),
  ('recado rojo', 'pate-achiote'),
  ('pasta de achiote', 'pate-achiote'),
  ('pate de rocou', 'pate-achiote'),
  ('queso oaxaca', 'queso-oaxaca'),
  ('fromage d oaxaca', 'queso-oaxaca'),
  ('quesillo', 'queso-oaxaca'),
  ('queso quesillo', 'queso-oaxaca'),
  ('queso fresco', 'queso-fresco'),
  ('fromage queso fresco', 'queso-fresco'),
  ('mais pozolero', 'mais-pozole'),
  ('maiz pozolero', 'mais-pozole'),
  ('hominy', 'mais-pozole'),
  ('mais pour pozole', 'mais-pozole'),
  ('mais nixtamalise', 'mais-pozole'),
  ('masa harina', 'masa-harina'),
  ('maseca', 'masa-harina'),
  ('harina de maiz nixtamalizado', 'masa-harina'),
  ('farine de mais nixtamalise', 'masa-harina'),
  ('masa', 'masa-harina'),
  ('tortilla de mais', 'tortilla-mais'),
  ('tortillas de mais', 'tortilla-mais'),
  ('tortillas mais', 'tortilla-mais'),
  ('tostadas', 'tortilla-mais'),
  ('tortillas de maiz', 'tortilla-mais'),
  ('salsa lizano', 'salsa-lizano'),
  ('sauce lizano', 'salsa-lizano'),
  ('lizano', 'salsa-lizano'),
  ('carne seca', 'boeuf-carne-seca'),
  ('carne de sol', 'boeuf-carne-seca'),
  ('charque', 'boeuf-carne-seca'),
  ('boeuf seche sale', 'boeuf-carne-seca'),
  ('clou de girofle', 'clou-girofle'),
  ('clous de girofle', 'clou-girofle'),
  ('girofle', 'clou-girofle'),
  ('origan', 'origan'),
  ('origan seche', 'origan'),
  ('origan mexicain', 'origan')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)
select i.id, v.diet from (values
  ('queso-oaxaca', 'vegan'),
  ('queso-fresco', 'vegan'),
  ('boeuf-carne-seca', 'vegetarian'),
  ('boeuf-carne-seca', 'vegan'),
  ('boeuf-carne-seca', 'pescetarian')
) as v(slug, diet) join public.ingredients i on i.slug = v.slug;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.allergen from (values
  ('queso-oaxaca', 'milk'),
  ('queso-fresco', 'milk')
) as v(slug, allergen) join public.ingredients i on i.slug = v.slug;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('chipotle-adobo'),
  ('piment-guajillo'),
  ('piment-ancho'),
  ('piloncillo'),
  ('piment-poblano'),
  ('tomatille'),
  ('pate-achiote'),
  ('queso-oaxaca'),
  ('queso-fresco'),
  ('mais-pozole'),
  ('masa-harina'),
  ('tortilla-mais'),
  ('salsa-lizano'),
  ('boeuf-carne-seca'),
  ('clou-girofle'),
  ('origan')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Valeurs nutritionnelles pour 100 g (Anses, table Ciqual 2025, licence ouverte Etalab).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, v.code, v.name, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt from (values
  ('tortilla-mais', 7813, 'Tortilla souple (à garnir), à base de maïs', 316.0, 6.08, 58.0, 2.37, 5.57, 1.13, 3.57, 1.4),
  ('clou-girofle', 11052, 'Clou de girofle', 335.0, 5.97, 31.6, 2.38, 13.0, 3.95, 33.9, 0.69),
  ('origan', 11035, 'Origan, séché', 265.0, 9.0, 26.4, 4.09, 4.28, 1.55, 42.5, 0.063)
) as v(slug, code, name, kcal, p, c, s, f, sf, fi, salt)
join public.ingredients i on i.slug = v.slug;

-- Absents de Ciqual : médiane des produits référencés sur Open Food Facts (ODbL), pour 100 g.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('chipotle-adobo', 66.67, 2.94, 10.0, 5.88, 1.0, 0.0, 3.33, 2.0, 'Médiane de 69 boîtes de piments chipotle en sauce adobo référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sucres et sel sur 68, fibres sur 61, acides gras saturés sur 59.'),
  ('piloncillo', 375.0, 0.0, 98.77, 98.77, 0.0, 0.0, 0.0, 0.0, 'Médiane de 18 piloncillos référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; protéines sur 17, fibres et acides gras saturés sur 14.'),
  ('queso-oaxaca', 286.0, 21.5, 3.53, 1.6, 21.13, 14.08, 0.0, 1.7, 'Médiane de 67 fromages d''Oaxaca référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; acides gras saturés sur 62, sel sur 59, sucres sur 54, fibres sur 47.'),
  ('queso-fresco', 184.0, 11.0, 3.6, 3.6, 14.0, 8.2, null, 0.88, 'Médiane de 9 queso fresco référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sucres et acides gras saturés sur 8, fibres non renseignées.'),
  ('mais-pozole', 61.54, 1.54, 12.5, 0.63, 0.77, 0.0, 1.54, 0.8, 'Médiane de 51 conserves de maïs hominy référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; sucres et sel sur 50, acides gras saturés sur 48.'),
  ('masa-harina', 366.67, 7.14, 73.33, 1.0, 4.0, 0.0, 7.14, 0.0, 'Médiane de 17 masa harina référencés sur Open Food Facts (ODbL), relevée le 28 décembre 2026 ; fibres sur 13, acides gras saturés et sel sur 12.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;

update public.recipes r set slug = v.slug, title = v.title, description = v.description,
  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,
  rest_minutes = v.rest, tags = v.tags
from (values
  ('albondigas-sauce-tomate-pimentee-riz', 'albondigas-sauce-tomate-pimentee-riz', 'Albóndigas mexicaines au riz, sauce tomate au chipotle', 'Les boulettes du Mexique, cousines des espagnoles : du bœuf haché au riz, à la menthe et au cumin, mijoté dans une sauce de tomate fumée au chipotle en adobo avec des carottes et des courgettes. Avec du riz rouge.', 'Se gardent 4 jours au réfrigérateur et 3 mois au congélateur.', 4, 30, 40, array['plat', 'mijote', 'monde']::text[], 0),
  ('tinga-poulet-tostadas-haricots', 'tinga-poulet-tostadas-haricots', 'Tinga de poulet au chipotle, tostadas aux haricots noirs', 'Le poulet effiloché de Puebla, mijoté dans une sauce de tomates et d''oignons fondus relevée de chipotle en adobo, servi sur des tortillas de maïs croustillantes tartinées de haricots noirs écrasés, avec de la salade, du queso fresco et de la crème.', 'La tinga se garde 3 jours au réfrigérateur ; les tostadas, au moment.', 4, 25, 35, array['plat', 'monde']::text[], 0),
  ('birria-boeuf-consome-tacos', 'birria-boeuf-consome-tacos', 'Birria de bœuf, tacos trempés dans leur bouillon', 'La spécialité de Jalisco devenue célèbre dans le monde entier : du bœuf mijoté longuement dans un bouillon rouge aux piments guajillo et ancho, au cumin, à l''origan, au clou de girofle, à la cannelle et au vinaigre, effiloché en tacos au fromage d''Oaxaca dorés à la poêle, qu''on trempe dans le consommé.', 'Le bœuf et le bouillon se gardent 4 jours au réfrigérateur et 3 mois au congélateur.', 4, 30, 180, array['plat', 'mijote', 'monde', 'batch-cooking']::text[], 0),
  ('mole-poulet-chocolat-riz', 'mole-poulet-chocolat-riz', 'Mole de poulet aux piments ancho et guajillo, au chocolat, riz', 'Une version de tous les jours du mole poblano, la grande sauce des fêtes de Puebla : du poulet mijoté dans une sauce sombre de piments ancho et guajillo, de tomate, d''oignon, de cacahuètes, de sésame, de raisins secs, de cannelle, de clou de girofle et de chocolat noir, ni sucrée ni amère.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 30, 60, array['plat', 'mijote', 'monde']::text[], 0),
  ('capirotada-pain-sirop-cannelle-raisins', 'capirotada-pain-sirop-cannelle-raisins', 'Capirotada, pudding de pain au sirop de piloncillo et de cannelle', 'Le dessert du Carême au Mexique, pour ne rien perdre du pain : des tranches de pain dorées au beurre, imbibées d''un sirop de piloncillo à la cannelle, en couches avec des raisins secs, des cacahuètes et du queso fresco, cuites au four.', 'Se garde 3 jours au réfrigérateur ; réchauffer au four.', 6, 20, 30, array['dessert', 'four', 'monde', 'anti-gaspi']::text[], 0),
  ('champurrado-chocolat-mais-cannelle', 'champurrado-chocolat-mais-cannelle', 'Champurrado, chocolat chaud épais à la masa et à la cannelle', 'La boisson des matins froids et des fêtes des morts au Mexique : un atole, une bouillie de masa délayée dans du lait, épaissie et parfumée au chocolat, à la cannelle et au piloncillo, qu''on boit brûlant avec des churros ou du pain sucré.', 'Se garde 2 jours au réfrigérateur ; réchauffer en fouettant avec un peu de lait.', 4, 5, 15, array['boisson', 'petit-dejeuner', 'monde']::text[], 0),
  ('chiles-rellenos-poivrons-fromage-riz', 'chiles-rellenos-poivrons-fromage-riz', 'Chiles rellenos, piments poblanos farcis au fromage en beignet, sauce tomate', 'Le plat des jours de fête de Puebla : des piments poblanos grillés et pelés, farcis de fromage d''Oaxaca, enrobés d''une pâte légère aux œufs montés, frits et servis dans une sauce tomate. Avec du riz.', 'Meilleurs tout juste faits ; la sauce se garde 3 jours.', 4, 40, 40, array['plat', 'poele', 'monde']::text[], 0),
  ('chili-verde-porc-poivron-vert-citron-vert', 'chili-verde-porc-poivron-vert-citron-vert', 'Chili verde, porc mijoté aux tomatilles et aux piments poblanos', 'Le chili vert du Nouveau-Mexique, sans tomate rouge : de l''épaule de porc mijotée dans une sauce verte de tomatilles et de piments poblanos grillés, d''oignon, d''ail, de cumin et de coriandre. Avec du riz et de la crème.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur.', 4, 25, 100, array['plat', 'mijote', 'monde', 'batch-cooking']::text[], 0),
  ('cochinita-pibil-porc-orange-oignons', 'cochinita-pibil-porc-orange-oignons', 'Cochinita pibil, porc du Yucatán à l''achiote et aux oignons marinés', 'Le porc du Yucatán, traditionnellement cuit dans un four en terre : de l''épaule marinée à la pâte d''achiote, au jus d''orange, au vinaigre et à l''ail, cuite très longtemps à l''étouffée jusqu''à s''effilocher, servie avec des oignons rouges marinés au citron vert et des tortillas de maïs.', 'Le porc se garde 4 jours au réfrigérateur et 3 mois au congélateur ; les oignons, 1 semaine.', 4, 25, 180, array['plat', 'four', 'monde', 'batch-cooking']::text[], 240),
  ('pozole-rojo-porc-mais', 'pozole-rojo-porc-mais', 'Pozole rojo, soupe de maïs pozolero et de porc aux piments', 'La soupe des grandes fêtes mexicaines : du porc cuit longuement dans un bouillon rouge aux piments guajillo et ancho avec de gros grains de maïs pozolero, servie avec des garnitures fraîches que chacun ajoute, chou émincé, radis, oignon, origan, citron vert et tostadas.', 'Se garde 4 jours au réfrigérateur et 3 mois au congélateur, sans les garnitures.', 4, 25, 120, array['soupe', 'plat', 'mijote', 'monde']::text[], 0),
  ('sopes-chorizo-haricots-salade', 'sopes-chorizo-haricots-salade', 'Sopes au chorizo et aux haricots, crème et salade', 'Les petites galettes épaisses de maïs aux bords pincés des marchés mexicains : une pâte de masa harina cuite à la poêle, garnie de haricots noirs, de chorizo et pommes de terre, de salade, de queso fresco et de crème.', 'Les sopes se gardent 1 jour ; réchauffer à la poêle avant de garnir.', 4, 35, 25, array['plat', 'poele', 'monde']::text[], 15),
  ('tlayudas-haricots-chorizo-fromage', 'tlayudas-haricots-chorizo-fromage', 'Tlayudas d''Oaxaca, grandes tortillas de maïs croustillantes aux haricots et au chorizo', 'La « pizza » des marchés d''Oaxaca : une grande tortilla de maïs grillée jusqu''à être croustillante, tartinée de haricots noirs écrasés, garnie de chorizo, de quesillo fondu, de chou, de tomate et d''avocat.', 'Meilleures tout juste faites.', 4, 20, 20, array['plat', 'four', 'monde']::text[], 0),
  ('gallo-pinto-oeufs-plantain', 'gallo-pinto-oeufs-plantain', 'Gallo pinto, riz aux haricots noirs à la salsa Lizano, œufs et plantain', 'Le petit-déjeuner du Costa Rica et du Nicaragua : du riz de la veille sauté avec des haricots noirs, de l''oignon, du poivron, de la coriandre et de la salsa Lizano, servi avec des œufs au plat et de la banane plantain.', 'Le gallo pinto se garde 2 jours au réfrigérateur ; les œufs, au moment.', 4, 10, 20, array['petit-dejeuner', 'sale', 'poele', 'monde', 'anti-gaspi']::text[], 0),
  ('escondidinho-boeuf-manioc', 'escondidinho-boeuf-manioc', 'Escondidinho de carne seca, bœuf séché sous une purée de manioc gratinée', 'Le gratin brésilien « petit caché » : de la carne seca, le bœuf séché et salé du Nordeste, dessalée, cuite puis effilochée avec des tomates et de l''oignon, cachée sous une purée de manioc au beurre et gratinée au fromage.', 'Se garde 3 jours au réfrigérateur et 2 mois au congélateur.', 4, 30, 120, array['plat', 'four', 'mijote', 'monde', 'batch-cooking']::text[], 1440)
) as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)
where r.slug = v.old_slug and r.household_id is null;

do $$
begin
  if (select count(*) from public.recipes where slug in ('albondigas-sauce-tomate-pimentee-riz', 'tinga-poulet-tostadas-haricots', 'birria-boeuf-consome-tacos', 'mole-poulet-chocolat-riz', 'capirotada-pain-sirop-cannelle-raisins', 'champurrado-chocolat-mais-cannelle', 'chiles-rellenos-poivrons-fromage-riz', 'chili-verde-porc-poivron-vert-citron-vert', 'cochinita-pibil-porc-orange-oignons', 'pozole-rojo-porc-mais', 'sopes-chorizo-haricots-salade', 'tlayudas-haricots-chorizo-fromage', 'gallo-pinto-oeufs-plantain', 'escondidinho-boeuf-manioc') and household_id is null) <> 14 then
    raise exception 'Recette à corriger introuvable.';
  end if;
end;
$$;

delete from public.recipe_ingredients ri using public.recipes r
where r.id = ri.recipe_id and r.household_id is null and r.slug in ('albondigas-sauce-tomate-pimentee-riz', 'tinga-poulet-tostadas-haricots', 'birria-boeuf-consome-tacos', 'mole-poulet-chocolat-riz', 'capirotada-pain-sirop-cannelle-raisins', 'champurrado-chocolat-mais-cannelle', 'chiles-rellenos-poivrons-fromage-riz', 'chili-verde-porc-poivron-vert-citron-vert', 'cochinita-pibil-porc-orange-oignons', 'pozole-rojo-porc-mais', 'sopes-chorizo-haricots-salade', 'tlayudas-haricots-chorizo-fromage', 'gallo-pinto-oeufs-plantain', 'escondidinho-boeuf-manioc');

delete from public.recipe_steps st using public.recipes r
where r.id = st.recipe_id and r.household_id is null and r.slug in ('albondigas-sauce-tomate-pimentee-riz', 'tinga-poulet-tostadas-haricots', 'birria-boeuf-consome-tacos', 'mole-poulet-chocolat-riz', 'capirotada-pain-sirop-cannelle-raisins', 'champurrado-chocolat-mais-cannelle', 'chiles-rellenos-poivrons-fromage-riz', 'chili-verde-porc-poivron-vert-citron-vert', 'cochinita-pibil-porc-orange-oignons', 'pozole-rojo-porc-mais', 'sopes-chorizo-haricots-salade', 'tlayudas-haricots-chorizo-fromage', 'gallo-pinto-oeufs-plantain', 'escondidinho-boeuf-manioc');

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('albondigas-sauce-tomate-pimentee-riz', 'boeuf-hache', 500, 'g', false, null, 0),
  ('albondigas-sauce-tomate-pimentee-riz', 'riz', 300, 'g', false, 'dont 60 g dans les boulettes', 1),
  ('albondigas-sauce-tomate-pimentee-riz', 'oeuf', 1, 'piece', false, null, 2),
  ('albondigas-sauce-tomate-pimentee-riz', 'menthe', 10, 'g', false, null, 3),
  ('albondigas-sauce-tomate-pimentee-riz', 'cumin', 2, 'g', false, null, 4),
  ('albondigas-sauce-tomate-pimentee-riz', 'oignon', 1, 'piece', false, null, 5),
  ('albondigas-sauce-tomate-pimentee-riz', 'ail', 3, 'piece', false, null, 6),
  ('albondigas-sauce-tomate-pimentee-riz', 'tomate-concassee', 600, 'g', false, null, 7),
  ('albondigas-sauce-tomate-pimentee-riz', 'chipotle-adobo', 40, 'g', false, 'deux piments et un peu de sauce', 8),
  ('albondigas-sauce-tomate-pimentee-riz', 'carotte', 2, 'piece', false, null, 9),
  ('albondigas-sauce-tomate-pimentee-riz', 'courgette', 1, 'piece', false, null, 10),
  ('albondigas-sauce-tomate-pimentee-riz', 'bouillon-boeuf', 1, 'piece', false, null, 11),
  ('albondigas-sauce-tomate-pimentee-riz', 'eau', 400, 'ml', false, null, 12),
  ('albondigas-sauce-tomate-pimentee-riz', 'huile-tournesol', 2, 'tbsp', false, null, 13),
  ('tinga-poulet-tostadas-haricots', 'poulet-filet', 450, 'g', false, null, 0),
  ('tinga-poulet-tostadas-haricots', 'oignon', 2, 'piece', false, null, 1),
  ('tinga-poulet-tostadas-haricots', 'ail', 3, 'piece', false, null, 2),
  ('tinga-poulet-tostadas-haricots', 'tomate-concassee', 400, 'g', false, null, 3),
  ('tinga-poulet-tostadas-haricots', 'chipotle-adobo', 40, 'g', false, 'deux piments et un peu de sauce', 4),
  ('tinga-poulet-tostadas-haricots', 'huile-tournesol', 3, 'tbsp', false, null, 5),
  ('tinga-poulet-tostadas-haricots', 'haricot-noir', 400, 'g', false, 'égouttés', 6),
  ('tinga-poulet-tostadas-haricots', 'tortilla-mais', 240, 'g', false, 'huit petites', 7),
  ('tinga-poulet-tostadas-haricots', 'salade', 1, 'piece', false, null, 8),
  ('tinga-poulet-tostadas-haricots', 'queso-fresco', 60, 'g', false, null, 9),
  ('tinga-poulet-tostadas-haricots', 'creme', 60, 'ml', false, null, 10),
  ('tinga-poulet-tostadas-haricots', 'avocat', 1, 'piece', false, null, 11),
  ('birria-boeuf-consome-tacos', 'boeuf-paleron', 650, 'g', false, 'en gros morceaux', 0),
  ('birria-boeuf-consome-tacos', 'piment-guajillo', 40, 'g', false, 'équeutés et épépinés', 1),
  ('birria-boeuf-consome-tacos', 'piment-ancho', 20, 'g', false, 'équeutés et épépinés', 2),
  ('birria-boeuf-consome-tacos', 'tomate', 3, 'piece', false, null, 3),
  ('birria-boeuf-consome-tacos', 'oignon', 2, 'piece', false, null, 4),
  ('birria-boeuf-consome-tacos', 'ail', 5, 'piece', false, null, 5),
  ('birria-boeuf-consome-tacos', 'cumin', 3, 'g', false, null, 6),
  ('birria-boeuf-consome-tacos', 'origan', 1, 'g', false, null, 7),
  ('birria-boeuf-consome-tacos', 'clou-girofle', 0.5, 'g', false, 'trois clous', 8),
  ('birria-boeuf-consome-tacos', 'cannelle', 1, 'g', false, null, 9),
  ('birria-boeuf-consome-tacos', 'laurier', 2, 'piece', false, null, 10),
  ('birria-boeuf-consome-tacos', 'vinaigre', 3, 'tbsp', false, null, 11),
  ('birria-boeuf-consome-tacos', 'bouillon-boeuf', 1, 'piece', false, null, 12),
  ('birria-boeuf-consome-tacos', 'eau', 1500, 'ml', false, null, 13),
  ('birria-boeuf-consome-tacos', 'tortilla-mais', 300, 'g', false, 'dix petites', 14),
  ('birria-boeuf-consome-tacos', 'queso-oaxaca', 150, 'g', false, 'effiloché', 15),
  ('birria-boeuf-consome-tacos', 'coriandre', 20, 'g', false, null, 16),
  ('birria-boeuf-consome-tacos', 'jus-citron-vert', 2, 'tbsp', false, null, 17),
  ('mole-poulet-chocolat-riz', 'poulet-haut-cuisse', 700, 'g', false, 'en morceaux', 0),
  ('mole-poulet-chocolat-riz', 'piment-ancho', 40, 'g', false, 'équeutés et épépinés', 1),
  ('mole-poulet-chocolat-riz', 'piment-guajillo', 20, 'g', false, 'équeutés et épépinés', 2),
  ('mole-poulet-chocolat-riz', 'tomate', 3, 'piece', false, null, 3),
  ('mole-poulet-chocolat-riz', 'oignon', 1, 'piece', false, null, 4),
  ('mole-poulet-chocolat-riz', 'ail', 3, 'piece', false, null, 5),
  ('mole-poulet-chocolat-riz', 'cacahuete', 50, 'g', false, null, 6),
  ('mole-poulet-chocolat-riz', 'graine-sesame', 15, 'g', false, 'dont un peu pour servir', 7),
  ('mole-poulet-chocolat-riz', 'raisin-sec', 30, 'g', false, null, 8),
  ('mole-poulet-chocolat-riz', 'cannelle', 1, 'g', false, null, 9),
  ('mole-poulet-chocolat-riz', 'clou-girofle', 0.5, 'g', false, 'trois clous', 10),
  ('mole-poulet-chocolat-riz', 'chocolat-noir', 40, 'g', false, null, 11),
  ('mole-poulet-chocolat-riz', 'pain', 30, 'g', false, null, 12),
  ('mole-poulet-chocolat-riz', 'bouillon-volaille', 1, 'piece', false, null, 13),
  ('mole-poulet-chocolat-riz', 'eau', 500, 'ml', false, null, 14),
  ('mole-poulet-chocolat-riz', 'huile-tournesol', 3, 'tbsp', false, null, 15),
  ('mole-poulet-chocolat-riz', 'riz', 300, 'g', false, null, 16),
  ('capirotada-pain-sirop-cannelle-raisins', 'pain', 300, 'g', false, 'rassis, en tranches', 0),
  ('capirotada-pain-sirop-cannelle-raisins', 'beurre', 60, 'g', false, null, 1),
  ('capirotada-pain-sirop-cannelle-raisins', 'piloncillo', 150, 'g', false, null, 2),
  ('capirotada-pain-sirop-cannelle-raisins', 'eau', 400, 'ml', false, null, 3),
  ('capirotada-pain-sirop-cannelle-raisins', 'cannelle', 3, 'g', false, 'ou un bâton', 4),
  ('capirotada-pain-sirop-cannelle-raisins', 'clou-girofle', 0.3, 'g', false, 'deux clous', 5),
  ('capirotada-pain-sirop-cannelle-raisins', 'raisin-sec', 60, 'g', false, null, 6),
  ('capirotada-pain-sirop-cannelle-raisins', 'cacahuete', 50, 'g', false, null, 7),
  ('capirotada-pain-sirop-cannelle-raisins', 'queso-fresco', 60, 'g', false, null, 8),
  ('champurrado-chocolat-mais-cannelle', 'masa-harina', 50, 'g', false, null, 0),
  ('champurrado-chocolat-mais-cannelle', 'lait', 800, 'ml', false, null, 1),
  ('champurrado-chocolat-mais-cannelle', 'eau', 200, 'ml', false, null, 2),
  ('champurrado-chocolat-mais-cannelle', 'chocolat-noir', 80, 'g', false, null, 3),
  ('champurrado-chocolat-mais-cannelle', 'piloncillo', 50, 'g', false, null, 4),
  ('champurrado-chocolat-mais-cannelle', 'cannelle', 2, 'g', false, 'ou un bâton', 5),
  ('chiles-rellenos-poivrons-fromage-riz', 'piment-poblano', 500, 'g', false, 'quatre gros', 0),
  ('chiles-rellenos-poivrons-fromage-riz', 'queso-oaxaca', 300, 'g', false, null, 1),
  ('chiles-rellenos-poivrons-fromage-riz', 'oeuf', 4, 'piece', false, 'blancs et jaunes séparés', 2),
  ('chiles-rellenos-poivrons-fromage-riz', 'farine', 40, 'g', false, null, 3),
  ('chiles-rellenos-poivrons-fromage-riz', 'huile-tournesol', 60, 'ml', false, 'pour la friture', 4),
  ('chiles-rellenos-poivrons-fromage-riz', 'tomate', 4, 'piece', false, null, 5),
  ('chiles-rellenos-poivrons-fromage-riz', 'oignon', 1, 'piece', false, null, 6),
  ('chiles-rellenos-poivrons-fromage-riz', 'ail', 2, 'piece', false, null, 7),
  ('chiles-rellenos-poivrons-fromage-riz', 'piment', 1, 'g', false, null, 8),
  ('chiles-rellenos-poivrons-fromage-riz', 'riz', 280, 'g', false, null, 9),
  ('chili-verde-porc-poivron-vert-citron-vert', 'porc-epaule', 800, 'g', false, 'en cubes', 0),
  ('chili-verde-porc-poivron-vert-citron-vert', 'tomatille', 500, 'g', false, 'sans leur enveloppe', 1),
  ('chili-verde-porc-poivron-vert-citron-vert', 'piment-poblano', 250, 'g', false, 'deux gros', 2),
  ('chili-verde-porc-poivron-vert-citron-vert', 'piment', 3, 'g', false, null, 3),
  ('chili-verde-porc-poivron-vert-citron-vert', 'oignon', 2, 'piece', false, null, 4),
  ('chili-verde-porc-poivron-vert-citron-vert', 'ail', 4, 'piece', false, null, 5),
  ('chili-verde-porc-poivron-vert-citron-vert', 'cumin', 3, 'g', false, null, 6),
  ('chili-verde-porc-poivron-vert-citron-vert', 'coriandre', 25, 'g', false, null, 7),
  ('chili-verde-porc-poivron-vert-citron-vert', 'bouillon-volaille', 1, 'piece', false, null, 8),
  ('chili-verde-porc-poivron-vert-citron-vert', 'eau', 400, 'ml', false, null, 9),
  ('chili-verde-porc-poivron-vert-citron-vert', 'huile-tournesol', 2, 'tbsp', false, null, 10),
  ('chili-verde-porc-poivron-vert-citron-vert', 'riz', 240, 'g', false, null, 11),
  ('chili-verde-porc-poivron-vert-citron-vert', 'creme', 100, 'ml', false, null, 12),
  ('cochinita-pibil-porc-orange-oignons', 'porc-epaule', 650, 'g', false, 'en gros morceaux', 0),
  ('cochinita-pibil-porc-orange-oignons', 'pate-achiote', 50, 'g', false, null, 1),
  ('cochinita-pibil-porc-orange-oignons', 'jus-orange', 200, 'ml', false, null, 2),
  ('cochinita-pibil-porc-orange-oignons', 'vinaigre', 3, 'tbsp', false, null, 3),
  ('cochinita-pibil-porc-orange-oignons', 'ail', 4, 'piece', false, null, 4),
  ('cochinita-pibil-porc-orange-oignons', 'cumin', 1, 'g', false, null, 5),
  ('cochinita-pibil-porc-orange-oignons', 'laurier', 2, 'piece', false, null, 6),
  ('cochinita-pibil-porc-orange-oignons', 'oignon-rouge', 2, 'piece', false, null, 7),
  ('cochinita-pibil-porc-orange-oignons', 'jus-citron-vert', 4, 'tbsp', false, null, 8),
  ('cochinita-pibil-porc-orange-oignons', 'tortilla-mais', 300, 'g', false, 'dix petites', 9),
  ('cochinita-pibil-porc-orange-oignons', 'haricot-noir', 400, 'g', false, 'égouttés', 10),
  ('pozole-rojo-porc-mais', 'porc-epaule', 700, 'g', false, 'en cubes', 0),
  ('pozole-rojo-porc-mais', 'mais-pozole', 600, 'g', false, 'égoutté et rincé', 1),
  ('pozole-rojo-porc-mais', 'piment-guajillo', 30, 'g', false, 'équeutés et épépinés', 2),
  ('pozole-rojo-porc-mais', 'piment-ancho', 15, 'g', false, 'équeutés et épépinés', 3),
  ('pozole-rojo-porc-mais', 'oignon', 2, 'piece', false, null, 4),
  ('pozole-rojo-porc-mais', 'ail', 4, 'piece', false, null, 5),
  ('pozole-rojo-porc-mais', 'cumin', 1, 'g', false, null, 6),
  ('pozole-rojo-porc-mais', 'origan', 1, 'g', false, null, 7),
  ('pozole-rojo-porc-mais', 'laurier', 2, 'piece', false, null, 8),
  ('pozole-rojo-porc-mais', 'bouillon-volaille', 1, 'piece', false, null, 9),
  ('pozole-rojo-porc-mais', 'eau', 1800, 'ml', false, null, 10),
  ('pozole-rojo-porc-mais', 'chou-vert', 200, 'g', false, null, 11),
  ('pozole-rojo-porc-mais', 'radis', 100, 'g', false, null, 12),
  ('pozole-rojo-porc-mais', 'jus-citron-vert', 3, 'tbsp', false, null, 13),
  ('pozole-rojo-porc-mais', 'tortilla-mais', 120, 'g', false, 'quatre petites', 14),
  ('sopes-chorizo-haricots-salade', 'masa-harina', 300, 'g', false, null, 0),
  ('sopes-chorizo-haricots-salade', 'eau', 380, 'ml', false, 'chaude', 1),
  ('sopes-chorizo-haricots-salade', 'sel', 4, 'g', false, null, 2),
  ('sopes-chorizo-haricots-salade', 'huile-tournesol', 2, 'tbsp', false, null, 3),
  ('sopes-chorizo-haricots-salade', 'haricot-noir', 400, 'g', false, 'égouttés', 4),
  ('sopes-chorizo-haricots-salade', 'chorizo', 150, 'g', false, null, 5),
  ('sopes-chorizo-haricots-salade', 'pomme-de-terre', 300, 'g', false, null, 6),
  ('sopes-chorizo-haricots-salade', 'salade', 1, 'piece', false, null, 7),
  ('sopes-chorizo-haricots-salade', 'queso-fresco', 100, 'g', false, null, 8),
  ('sopes-chorizo-haricots-salade', 'creme', 100, 'ml', false, null, 9),
  ('sopes-chorizo-haricots-salade', 'tomate', 2, 'piece', false, null, 10),
  ('sopes-chorizo-haricots-salade', 'piment', 1, 'g', false, null, 11),
  ('tlayudas-haricots-chorizo-fromage', 'tortilla-mais', 320, 'g', false, 'quatre grandes', 0),
  ('tlayudas-haricots-chorizo-fromage', 'haricot-noir', 400, 'g', false, 'égouttés', 1),
  ('tlayudas-haricots-chorizo-fromage', 'chorizo', 150, 'g', false, null, 2),
  ('tlayudas-haricots-chorizo-fromage', 'queso-oaxaca', 200, 'g', false, 'effiloché', 3),
  ('tlayudas-haricots-chorizo-fromage', 'chou-rouge', 200, 'g', false, null, 4),
  ('tlayudas-haricots-chorizo-fromage', 'tomate', 2, 'piece', false, null, 5),
  ('tlayudas-haricots-chorizo-fromage', 'avocat', 1, 'piece', false, null, 6),
  ('tlayudas-haricots-chorizo-fromage', 'oignon', 1, 'piece', false, null, 7),
  ('tlayudas-haricots-chorizo-fromage', 'piment', 1, 'g', false, null, 8),
  ('tlayudas-haricots-chorizo-fromage', 'huile-tournesol', 1, 'tbsp', false, null, 9),
  ('tlayudas-haricots-chorizo-fromage', 'jus-citron-vert', 1, 'tbsp', false, null, 10),
  ('gallo-pinto-oeufs-plantain', 'riz', 200, 'g', false, 'cuit la veille', 0),
  ('gallo-pinto-oeufs-plantain', 'haricot-noir', 400, 'g', false, 'égouttés, avec un peu de jus', 1),
  ('gallo-pinto-oeufs-plantain', 'oignon', 1, 'piece', false, null, 2),
  ('gallo-pinto-oeufs-plantain', 'poivron', 1, 'piece', false, null, 3),
  ('gallo-pinto-oeufs-plantain', 'ail', 1, 'piece', false, null, 4),
  ('gallo-pinto-oeufs-plantain', 'coriandre', 15, 'g', false, null, 5),
  ('gallo-pinto-oeufs-plantain', 'salsa-lizano', 45, 'g', false, null, 6),
  ('gallo-pinto-oeufs-plantain', 'huile-tournesol', 2, 'tbsp', false, null, 7),
  ('gallo-pinto-oeufs-plantain', 'oeuf', 4, 'piece', false, null, 8),
  ('gallo-pinto-oeufs-plantain', 'banane-plantain', 1, 'piece', false, 'bien mûre', 9),
  ('escondidinho-boeuf-manioc', 'boeuf-carne-seca', 600, 'g', false, null, 0),
  ('escondidinho-boeuf-manioc', 'manioc', 1000, 'g', false, null, 1),
  ('escondidinho-boeuf-manioc', 'lait', 150, 'ml', false, null, 2),
  ('escondidinho-boeuf-manioc', 'beurre', 30, 'g', false, null, 3),
  ('escondidinho-boeuf-manioc', 'oignon', 1, 'piece', false, null, 4),
  ('escondidinho-boeuf-manioc', 'ail', 2, 'piece', false, null, 5),
  ('escondidinho-boeuf-manioc', 'tomate', 2, 'piece', false, null, 6),
  ('escondidinho-boeuf-manioc', 'persil', 10, 'g', false, null, 7),
  ('escondidinho-boeuf-manioc', 'mozzarella', 150, 'g', false, 'râpée', 8),
  ('escondidinho-boeuf-manioc', 'huile-tournesol', 1, 'tbsp', false, null, 9)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe and r.household_id is null
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('albondigas-sauce-tomate-pimentee-riz', 1, 'Mélanger le bœuf avec la part de riz cru des boulettes, l''œuf, la menthe hachée, le cumin, la moitié de l''ail et du sel, et façonner des boulettes.'),
  ('albondigas-sauce-tomate-pimentee-riz', 2, 'Mixer la tomate avec les chipotles et leur sauce ; faire revenir l''oignon et le reste d''ail hachés dans l''huile, 5 minutes, puis ajouter la tomate pimentée, l''eau et le bouillon.'),
  ('albondigas-sauce-tomate-pimentee-riz', 3, 'Ajouter les carottes et la courgette en dés, porter à frémissement et y poser les boulettes.'),
  ('albondigas-sauce-tomate-pimentee-riz', 4, 'Mijoter 35 minutes à couvert, sans remuer les premières minutes, jusqu''à ce que le riz des boulettes soit cuit ; cuire le reste du riz avec une louche de sauce.'),
  ('albondigas-sauce-tomate-pimentee-riz', 5, 'Servir les boulettes et leur sauce avec le riz.'),
  ('tinga-poulet-tostadas-haricots', 1, 'Pocher le poulet 15 minutes dans l''eau salée frémissante, puis l''effilocher.'),
  ('tinga-poulet-tostadas-haricots', 2, 'Faire fondre les oignons émincés dans une partie de l''huile, 10 minutes, puis ajouter l''ail, la tomate et les chipotles hachés avec leur sauce, et cuire 10 minutes.'),
  ('tinga-poulet-tostadas-haricots', 3, 'Ajouter le poulet et mijoter 5 minutes, jusqu''à ce qu''il soit bien enrobé ; écraser les haricots chauds avec du sel.'),
  ('tinga-poulet-tostadas-haricots', 4, 'Badigeonner les tortillas du reste d''huile et les cuire 8 minutes au four à 200 °C, jusqu''à ce qu''elles soient croustillantes.'),
  ('tinga-poulet-tostadas-haricots', 5, 'Tartiner de haricots, garnir de poulet, de salade émincée, de queso fresco émietté, de crème et d''avocat.'),
  ('birria-boeuf-consome-tacos', 1, 'Griller les piments à sec 30 secondes de chaque côté, les tremper 15 minutes dans de l''eau bouillante, puis griller les tomates, un oignon et l''ail, 8 minutes, jusqu''à ce qu''ils noircissent, et mixer le tout avec les épices et le vinaigre.'),
  ('birria-boeuf-consome-tacos', 2, 'Mettre le bœuf dans une marmite avec cette sauce, le laurier, l''eau et le bouillon, et mijoter 2 heures 30 à couvert, jusqu''à ce qu''il se défasse.'),
  ('birria-boeuf-consome-tacos', 3, 'Retirer le bœuf, l''effilocher, et dégraisser le bouillon en gardant la graisse rouge de la surface.'),
  ('birria-boeuf-consome-tacos', 4, 'Tremper les tortillas dans cette graisse, les garnir de bœuf et de fromage, les plier et les dorer à la poêle, 2 minutes de chaque côté.'),
  ('birria-boeuf-consome-tacos', 5, 'Servir avec un bol de bouillon chaud à l''oignon et à la coriandre hachés, et le jus de citron vert.'),
  ('mole-poulet-chocolat-riz', 1, 'Griller les piments à sec 30 secondes de chaque côté et les tremper 15 minutes dans de l''eau bouillante ; dorer le poulet salé dans une partie de l''huile, 8 minutes, puis le retirer.'),
  ('mole-poulet-chocolat-riz', 2, 'Faire revenir l''oignon, l''ail, les cacahuètes, le sésame, les raisins et le pain dans le reste d''huile, 5 minutes, jusqu''à ce qu''ils soient dorés.'),
  ('mole-poulet-chocolat-riz', 3, 'Mixer avec les piments égouttés, les tomates, la cannelle, le clou de girofle, l''eau et le bouillon en une sauce très lisse.'),
  ('mole-poulet-chocolat-riz', 4, 'Cuire la sauce 10 minutes en remuant, ajouter le chocolat et le poulet, et mijoter 35 minutes, jusqu''à ce que la sauce soit sombre et nappante ; cuire le riz.'),
  ('mole-poulet-chocolat-riz', 5, 'Servir le poulet nappé de mole et parsemé de sésame, avec le riz.'),
  ('capirotada-pain-sirop-cannelle-raisins', 1, 'Porter l''eau à ébullition avec le piloncillo, la cannelle et les clous de girofle, et cuire 10 minutes, jusqu''à un sirop léger.'),
  ('capirotada-pain-sirop-cannelle-raisins', 2, 'Dorer les tranches de pain dans le beurre, 2 minutes de chaque côté ; préchauffer le four à 180 °C.'),
  ('capirotada-pain-sirop-cannelle-raisins', 3, 'Disposer une couche de pain dans un plat, parsemer de raisins, de cacahuètes concassées et de queso fresco émietté, et recommencer.'),
  ('capirotada-pain-sirop-cannelle-raisins', 4, 'Arroser lentement de sirop chaud filtré, jusqu''à ce que le pain soit bien imbibé.'),
  ('capirotada-pain-sirop-cannelle-raisins', 5, 'Cuire 20 minutes, jusqu''à ce que le dessus soit doré, et servir tiède.'),
  ('champurrado-chocolat-mais-cannelle', 1, 'Délayer la masa harina dans l''eau tiède, jusqu''à ce qu''il n''y ait plus de grumeaux.'),
  ('champurrado-chocolat-mais-cannelle', 2, 'Chauffer le lait avec la cannelle et le piloncillo râpé, jusqu''à frémissement et jusqu''à ce que le piloncillo soit fondu.'),
  ('champurrado-chocolat-mais-cannelle', 3, 'Ajouter le chocolat haché et fouetter 2 minutes, jusqu''à ce qu''il soit fondu.'),
  ('champurrado-chocolat-mais-cannelle', 4, 'Verser la masa délayée en fouettant et cuire 8 minutes à feu doux, sans cesser de fouetter, jusqu''à ce que la boisson épaississe et nappe la cuillère.'),
  ('champurrado-chocolat-mais-cannelle', 5, 'Servir brûlant.'),
  ('chiles-rellenos-poivrons-fromage-riz', 1, 'Griller les poblanos entiers sous le gril du four, 15 minutes, en les retournant, jusqu''à ce que la peau noircisse, les laisser suer 10 minutes sous un linge, puis les peler et les épépiner par une fente.'),
  ('chiles-rellenos-poivrons-fromage-riz', 2, 'Les farcir de fromage effiloché, refermer et les rouler dans une partie de la farine ; cuire le riz.'),
  ('chiles-rellenos-poivrons-fromage-riz', 3, 'Mixer les tomates avec l''oignon, l''ail et le piment, et cuire 10 minutes, jusqu''à ce que la sauce épaississe.'),
  ('chiles-rellenos-poivrons-fromage-riz', 4, 'Monter les blancs en neige ferme, incorporer les jaunes et le reste de farine, enrober les poblanos et les frire 3 minutes de chaque côté, jusqu''à ce qu''ils soient dorés.'),
  ('chiles-rellenos-poivrons-fromage-riz', 5, 'Servir dans la sauce tomate avec le riz.'),
  ('chili-verde-porc-poivron-vert-citron-vert', 1, 'Griller les tomatilles et les poblanos sous le gril du four, 15 minutes, jusqu''à ce que la peau noircisse, peler et épépiner les poblanos, et mixer le tout avec la moitié de la coriandre.'),
  ('chili-verde-porc-poivron-vert-citron-vert', 2, 'Dorer le porc dans l''huile, 10 minutes, puis ajouter les oignons émincés, l''ail, le cumin et le piment, 5 minutes.'),
  ('chili-verde-porc-poivron-vert-citron-vert', 3, 'Ajouter la sauce verte, l''eau et le bouillon, couvrir et mijoter 1 heure 15, jusqu''à ce que le porc soit fondant.'),
  ('chili-verde-porc-poivron-vert-citron-vert', 4, 'Ajouter le reste de coriandre ; cuire le riz.'),
  ('chili-verde-porc-poivron-vert-citron-vert', 5, 'Servir avec le riz et la crème.'),
  ('cochinita-pibil-porc-orange-oignons', 1, 'Délayer la pâte d''achiote dans le jus d''orange et le vinaigre, mixer avec l''ail, le cumin et du sel, en enrober le porc et laisser mariner au moins 4 heures.'),
  ('cochinita-pibil-porc-orange-oignons', 2, 'Émincer finement les oignons rouges, les couvrir de jus de citron vert salé et les laisser rosir au moins 1 heure.'),
  ('cochinita-pibil-porc-orange-oignons', 3, 'Préchauffer le four à 160 °C ; mettre le porc et sa marinade avec le laurier dans une cocotte fermée hermétiquement, et cuire 3 heures, jusqu''à ce qu''il s''effiloche.'),
  ('cochinita-pibil-porc-orange-oignons', 4, 'Effilocher la viande dans son jus ; réchauffer les haricots et les tortillas.'),
  ('cochinita-pibil-porc-orange-oignons', 5, 'Servir le porc dans les tortillas avec les haricots et les oignons marinés.'),
  ('pozole-rojo-porc-mais', 1, 'Cuire le porc dans l''eau avec un oignon, l''ail, le laurier et le bouillon, 1 heure 15 à frémissement, en écumant.'),
  ('pozole-rojo-porc-mais', 2, 'Griller les piments à sec 30 secondes de chaque côté, les tremper 15 minutes dans de l''eau bouillante, puis les mixer avec le cumin et une louche de bouillon, et verser cette sauce dans la marmite en la filtrant.'),
  ('pozole-rojo-porc-mais', 3, 'Ajouter le maïs et mijoter 30 minutes, jusqu''à ce que le porc se défasse.'),
  ('pozole-rojo-porc-mais', 4, 'Pendant ce temps, griller les tortillas au four, 8 minutes, et émincer le chou, les radis et l''autre oignon.'),
  ('pozole-rojo-porc-mais', 5, 'Servir la soupe brûlante avec les garnitures, l''origan, le jus de citron vert et les tostadas.'),
  ('sopes-chorizo-haricots-salade', 1, 'Mélanger la masa harina, le sel et l''eau chaude, pétrir 3 minutes jusqu''à une pâte souple qui ne colle pas, et la laisser reposer 15 minutes sous un linge.'),
  ('sopes-chorizo-haricots-salade', 2, 'Cuire les pommes de terre en dés 12 minutes à l''eau salée, puis les faire dorer avec le chorizo en dés, 6 minutes ; écraser les haricots chauds avec le piment.'),
  ('sopes-chorizo-haricots-salade', 3, 'Façonner des galettes épaisses, les cuire à sec 2 minutes de chaque côté, puis pincer les bords pour former un petit rebord.'),
  ('sopes-chorizo-haricots-salade', 4, 'Les dorer dans l''huile, 2 minutes de chaque côté, jusqu''à ce qu''elles soient croustillantes dessous.'),
  ('sopes-chorizo-haricots-salade', 5, 'Garnir de haricots, de chorizo et pommes de terre, de salade émincée, de tomate, de queso fresco émietté et de crème.'),
  ('tlayudas-haricots-chorizo-fromage', 1, 'Préchauffer le four à 220 °C ; faire revenir l''oignon haché dans l''huile, 5 minutes, puis le chorizo en petits dés, 4 minutes.'),
  ('tlayudas-haricots-chorizo-fromage', 2, 'Écraser les haricots avec le piment et du sel, en ajoutant un peu d''eau si besoin, jusqu''à une purée tartinable.'),
  ('tlayudas-haricots-chorizo-fromage', 3, 'Tartiner les tortillas de haricots, parsemer de chorizo et de quesillo.'),
  ('tlayudas-haricots-chorizo-fromage', 4, 'Cuire 8 à 10 minutes, jusqu''à ce que les bords soient croustillants et le fromage fondu.'),
  ('tlayudas-haricots-chorizo-fromage', 5, 'Garnir de chou émincé au citron vert, de tomate et d''avocat en dés, et servir.'),
  ('gallo-pinto-oeufs-plantain', 1, 'Faire revenir l''oignon, le poivron et l''ail hachés dans un filet d''huile, 5 minutes.'),
  ('gallo-pinto-oeufs-plantain', 2, 'Ajouter les haricots et cuire 3 minutes.'),
  ('gallo-pinto-oeufs-plantain', 3, 'Ajouter le riz et la salsa Lizano, et sauter 5 minutes, jusqu''à ce que le riz prenne la couleur des haricots ; ajouter la coriandre.'),
  ('gallo-pinto-oeufs-plantain', 4, 'Dorer le plantain en tranches dans un filet d''huile, 3 minutes de chaque côté, et cuire les œufs au plat dans le reste.'),
  ('gallo-pinto-oeufs-plantain', 5, 'Servir le gallo pinto avec un œuf et du plantain, et la salsa Lizano à table.'),
  ('escondidinho-boeuf-manioc', 1, 'Dessaler la carne seca en cubes 24 heures dans l''eau froide au réfrigérateur, en changeant l''eau trois ou quatre fois, puis la cuire 1 heure 30 dans de l''eau à frémissement, jusqu''à ce qu''elle s''effiloche ; l''égoutter et l''effilocher.'),
  ('escondidinho-boeuf-manioc', 2, 'Pendant ce temps, éplucher le manioc, retirer la fibre centrale et le cuire 25 minutes dans l''eau salée, jusqu''à ce qu''il soit très tendre.'),
  ('escondidinho-boeuf-manioc', 3, 'Écraser le manioc avec le lait chaud et le beurre en purée lisse ; saler.'),
  ('escondidinho-boeuf-manioc', 4, 'Faire revenir l''oignon, l''ail et les tomates en dés dans l''huile, 8 minutes, puis ajouter la viande et le persil.'),
  ('escondidinho-boeuf-manioc', 5, 'Préchauffer le four à 200 °C, étaler la viande dans un plat, couvrir de purée et de fromage, et gratiner 20 minutes.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe and r.household_id is null;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.household_id is null and r.slug in ('albondigas-sauce-tomate-pimentee-riz', 'tinga-poulet-tostadas-haricots', 'birria-boeuf-consome-tacos', 'mole-poulet-chocolat-riz', 'capirotada-pain-sirop-cannelle-raisins', 'champurrado-chocolat-mais-cannelle', 'chiles-rellenos-poivrons-fromage-riz', 'chili-verde-porc-poivron-vert-citron-vert', 'cochinita-pibil-porc-orange-oignons', 'pozole-rojo-porc-mais', 'sopes-chorizo-haricots-salade', 'tlayudas-haricots-chorizo-fromage', 'gallo-pinto-oeufs-plantain', 'escondidinho-boeuf-manioc')) <> 168
    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id
      where r.household_id is null and r.slug in ('albondigas-sauce-tomate-pimentee-riz', 'tinga-poulet-tostadas-haricots', 'birria-boeuf-consome-tacos', 'mole-poulet-chocolat-riz', 'capirotada-pain-sirop-cannelle-raisins', 'champurrado-chocolat-mais-cannelle', 'chiles-rellenos-poivrons-fromage-riz', 'chili-verde-porc-poivron-vert-citron-vert', 'cochinita-pibil-porc-orange-oignons', 'pozole-rojo-porc-mais', 'sopes-chorizo-haricots-salade', 'tlayudas-haricots-chorizo-fromage', 'gallo-pinto-oeufs-plantain', 'escondidinho-boeuf-manioc')) <> 70 then
    raise exception 'Lignes manquantes dans la correction de recettes.';
  end if;
end;
$$;
