-- 0113 — Produits créés par les foyers ajoutés au catalogue commun (relevé du 2026-12-07).
--
--   Campanelle : forme de pâtes sèches (petites cloches à bord ondulé), variante des pâtes
--     comme les torti (0095) : une recette « pâtes » accepte des campanelle en stock.
--     Ciqual 9810 « Pâtes sèches, standard, crues », comme les autres pâtes sèches. Blé dur :
--     gluten. Prix : aucune source vérifiée (saisie du foyer).
--
-- Puis les produits « campanelle » créés par les foyers passent sur le produit commun
-- (public.promote_household_ingredients, 0106).

insert into public.ingredients (slug, name, category, default_dimension, is_validated, parent_id)
select 'pates-campanelle', 'Campanelle', 'feculents', 'mass', true, p.id
from public.ingredients p
where p.slug = 'pates' and p.household_id is null;

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('campanelle'),
  ('campanelles'),
  ('pates campanelle'),
  ('pates campanelles')
) as v(alias) join public.ingredients i on i.slug = 'pates-campanelle'
on conflict do nothing;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, 'gluten' from public.ingredients i where i.slug = 'pates-campanelle';

insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, 9810, 'Pâtes sèches, standard, crues', 364.0, 12.0, 72.7, 2.58, 1.6, 0.33, 2.91, 0.016
from public.ingredients i where i.slug = 'pates-campanelle';

insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from public.ingredients i
where i.slug = 'pates-campanelle';

select public.promote_household_ingredients(
  (select id from public.ingredients where slug = 'pates-campanelle'),
  array(select id from public.ingredients
        where household_id is not null and merged_into is null
          and public.normalize_alias(name) in (
            public.normalize_alias('campanelle'),
            public.normalize_alias('campanelles'),
            public.normalize_alias('pates campanelle'),
            public.normalize_alias('pates campanelles')))
);

do $$
declare
  v_id uuid := (select id from public.ingredients where slug = 'pates-campanelle');
begin
  if v_id is null
     or (select p.slug from public.ingredients c join public.ingredients p on p.id = c.parent_id
         where c.id = v_id) is distinct from 'pates'
     or not exists (select 1 from public.ingredient_nutrition where ingredient_id = v_id)
     or not exists (select 1 from public.ingredient_allergens
                    where ingredient_id = v_id and allergen_code = 'gluten')
     or not exists (select 1 from public.ingredient_price_sources where ingredient_id = v_id)
     or (select ingredient_id from public.ingredient_aliases
         where alias_normalized = public.normalize_alias('Campanelle')) is distinct from v_id then
    raise exception 'Campanelle : produit commun incomplet.';
  end if;
  if exists (select 1 from public.ingredients
             where household_id is not null and merged_into is null
               and public.normalize_alias(name) in (public.normalize_alias('campanelle'),
                                                    public.normalize_alias('campanelles'))) then
    raise exception 'Campanelle : des produits de foyer n''ont pas été promus.';
  end if;
end;
$$;
