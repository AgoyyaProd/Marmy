-- 0167 — Part comestible des morceaux pesés avec l'os ou la carcasse.
--
-- Les recettes pèsent ces morceaux tels qu'achetés (avec l'os), alors que Ciqual donne les
-- valeurs de la partie comestible. Sans correction, l'os était compté comme de la viande et
-- gonflait l'énergie et les protéines des plats (une cuisse de poulet de 250 g comptait
-- 250 g de viande).
--
-- Source des parts non comestibles (os) : USDA, Agricultural Research Service, National
-- Nutrient Database for Standard Reference, Legacy Release (avril 2018), champ « Refuse »
-- du fichier FOOD_DES, code de l'aliment entre parenthèses.
--
-- Seuls les morceaux toujours vendus avec l'os sont concernés. Les hauts de cuisse de poulet,
-- le gigot et l'agneau restent à 1 : les recettes les emploient tantôt avec l'os, tantôt
-- désossés. Le poulet entier reçoit enfin ses valeurs Ciqual, corrigées de sa carcasse.

alter table public.ingredient_nutrition
  add column edible_share numeric(4,3) not null default 1
    check (edible_share > 0 and edible_share <= 1);

comment on column public.ingredient_nutrition.edible_share is
  'Part comestible du poids acheté (1 = tout se mange). Les valeurs pour 100 g sont celles '
  'de la partie comestible ; le calcul les applique à poids × edible_share.';

update public.ingredient_nutrition n
set edible_share = v.share, note = v.note
from (values
  ('poulet-cuisse', 0.73, 'Viande et peau ; le poids à la pièce inclut l''os. Part comestible 73 % (USDA SR Legacy 05075, cuisse entière : os 27 %).'),
  ('boeuf-plat-cotes', 0.73, 'Pesé avec l''os. Part comestible 73 % (USDA SR Legacy 13147, short ribs : os 27 %).'),
  ('porc-travers', 0.70, 'Pesé avec l''os. Part comestible 70 % (USDA SR Legacy 10088, spareribs : os 30 %).'),
  ('porc-cote', 0.66, 'Pesée avec l''os. Part comestible 66 % (USDA SR Legacy 10044, côte avec os : os 22 %, tissu conjonctif 12 %).'),
  ('agneau-cotelette', 0.73, 'Pesée avec l''os. Part comestible 73 % (USDA SR Legacy 17029, carré d''agneau : os 27 %).'),
  ('veau-jarret', 0.71, 'Tranches d''osso-buco pesées avec l''os. Part comestible 71 % (USDA SR Legacy 17276, jarret de veau : os 29 %).')
) as v(slug, share, note), public.ingredients i
where i.slug = v.slug and i.household_id is null and n.ingredient_id = i.id;

-- Poulet entier : valeurs Ciqual de la viande et de la peau crues, appliquées à 68 % du poids
-- (USDA SR Legacy 05006, poulet viande et peau : os 32 %).
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, note, edible_share)
select i.id, 36016, 'Poulet, viande et peau crues', 173.0, 21.5, 0.3, 0.0, 9.54, 2.46, 0.0,
  0.15, 'Poids avec carcasse. Part comestible 68 % (USDA SR Legacy 05006, poulet viande et peau : os 32 %).', 0.68
from public.ingredients i
where i.slug = 'poulet-entier' and i.household_id is null;

do $$
begin
  if (select count(*) from public.ingredient_nutrition n join public.ingredients i on i.id = n.ingredient_id
      where n.edible_share < 1) <> 7 then
    raise exception 'Part comestible : 7 ingrédients attendus.';
  end if;
end $$;
