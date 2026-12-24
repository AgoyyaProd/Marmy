-- 0137 — Valeurs nutritionnelles hors Ciqual, pour les ingrédients que la table Ciqual 2025 ne
-- connaît pas : la médiane des produits du commerce référencés sur Open Food Facts (base
-- ouverte, licence ODbL), avec le nombre de produits et la date dans la note.
-- Premiers ingrédients concernés : kimchi et gochujang (cuisine coréenne).

alter table public.ingredient_nutrition
  alter column ciqual_code drop not null,
  alter column ciqual_name drop not null;

-- Une ligne vient soit de Ciqual (avec son code), soit d'Open Food Facts (sans code, avec une
-- note qui dit d'où vient la médiane).
alter table public.ingredient_nutrition
  add constraint ingredient_nutrition_source_check check (
    (source = 'Ciqual 2025' and ciqual_code is not null and ciqual_name is not null)
    or (source = 'Open Food Facts' and ciqual_code is null and ciqual_name is null
        and note is not null)
  );

insert into public.ingredients (slug, name, category, default_dimension, density_g_per_ml,
  piece_weight_g, is_validated)
values
  ('kimchi', 'Kimchi', 'epicerie_salee', 'mass', null, null, true),
  ('gochujang', 'Gochujang', 'condiments', 'mass', null, null, true);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('kimchi', 'kimchi'),
  ('kimchis', 'kimchi'),
  ('kimchee', 'kimchi'),
  ('chou fermente coreen', 'kimchi'),
  ('gochujang', 'gochujang'),
  ('gochuchang', 'gochujang'),
  ('pate de piment coreenne', 'gochujang'),
  ('pate de piment fermentee', 'gochujang')
) as v(alias, slug) join public.ingredients i on i.slug = v.slug
on conflict do nothing;

-- Le kimchi classique contient de la sauce de poisson et souvent des crevettes salées ; le
-- gochujang, du blé et du soja.
insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, v.allergen from (values
  ('kimchi', 'fish'),
  ('kimchi', 'crustaceans'),
  ('gochujang', 'gluten'),
  ('gochujang', 'soy')
) as v(slug, allergen) join public.ingredients i on i.slug = v.slug;

insert into public.ingredient_diet_conflicts (ingredient_id, diet_code)
select i.id, v.diet from (values
  ('kimchi', 'vegetarian'),
  ('kimchi', 'vegan')
) as v(slug, diet) join public.ingredients i on i.slug = v.slug;

-- Prix : pas de catégorie Open Prices vérifiée, saisie manuelle uniquement.
insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from (values
  ('kimchi'),
  ('gochujang')
) as v(slug) join public.ingredients i on i.slug = v.slug;

-- Médianes Open Food Facts pour 100 g, relevées le 24 décembre 2026.
insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g, source, note)
select i.id, null, null, v.kcal, v.p, v.c, v.s, v.f, v.sf, v.fi, v.salt, 'Open Food Facts', v.note
from (values
  ('kimchi', 34.5, 1.65, 5.45, 2.0, 0.25, 0.1, 2.4, 1.8,
   'Médiane de 20 kimchis vendus en France (Open Food Facts, ODbL), relevée le 24 décembre 2026 ; fibres sur 15 produits.'),
  ('gochujang', 222.2, 5.56, 44.4, 27.8, 3.3, 0.0, 3.33, 6.33,
   'Médiane des 3 gochujangs référencés sur Open Food Facts (ODbL), relevée le 24 décembre 2026.')
) as v(slug, kcal, p, c, s, f, sf, fi, salt, note)
join public.ingredients i on i.slug = v.slug;
