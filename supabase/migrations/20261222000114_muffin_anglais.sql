-- 0114 — Muffin anglais (demandé le 2026-12-22, ticket E.Leclerc du 2026-12-14).
--
--   Petit pain rond à toaster, pour les « egg muffins » et sandwichs du matin. Compté à la
--   pièce : 62,5 g, d'après le paquet imprimé sur le ticket (4 muffins, 250 g).
--   Ciqual 7257 « Muffin anglais, petit pain spécial, préemballé ». Farine de blé : gluten.
--   Prix : aucune source vérifiée (tickets de caisse et saisie du foyer).

insert into public.ingredients (slug, name, category, default_dimension, piece_weight_g, is_validated)
values ('muffin-anglais', 'Muffin anglais', 'feculents', 'count', 62.5, true);

insert into public.ingredient_aliases (alias_normalized, ingredient_id)
select public.normalize_alias(v.alias), i.id from (values
  ('muffin anglais'),
  ('muffins anglais'),
  ('english muffin'),
  ('english muffins'),
  ('muffin blanc'),
  ('muffins blancs')
) as v(alias) join public.ingredients i on i.slug = 'muffin-anglais'
on conflict do nothing;

insert into public.ingredient_allergens (ingredient_id, allergen_code)
select i.id, 'gluten' from public.ingredients i where i.slug = 'muffin-anglais';

insert into public.ingredient_nutrition (ingredient_id, ciqual_code, ciqual_name, kcal,
  proteins_g, carbs_g, sugars_g, fat_g, saturated_fat_g, fiber_g, salt_g)
select i.id, 7257, 'Muffin anglais, petit pain spécial, préemballé', 228.0, 9.06, 42.5, 6.17,
  1.1, 0.43, 3.8, 0.9
from public.ingredients i where i.slug = 'muffin-anglais';

insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
select i.id, 'none', array[]::text[], false from public.ingredients i
where i.slug = 'muffin-anglais';

do $$
declare
  v_id uuid := (select id from public.ingredients where slug = 'muffin-anglais');
begin
  if v_id is null
     or not exists (select 1 from public.ingredient_nutrition where ingredient_id = v_id)
     or not exists (select 1 from public.ingredient_allergens
                    where ingredient_id = v_id and allergen_code = 'gluten')
     or not exists (select 1 from public.ingredient_price_sources where ingredient_id = v_id)
     or (select ingredient_id from public.ingredient_aliases
         where alias_normalized = public.normalize_alias('Muffin anglais')) is distinct from v_id then
    raise exception 'Muffin anglais : produit commun incomplet.';
  end if;
end;
$$;
