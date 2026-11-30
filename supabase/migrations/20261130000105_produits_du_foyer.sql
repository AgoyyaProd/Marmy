-- 0105 — Produits du foyer : un produit absent du catalogue commun peut être créé par un
-- foyer, pour lui seul (garde-manger, courses, produits évités).
--
-- - ingredients.household_id : null pour le catalogue commun, sinon le foyer propriétaire.
--   Un produit du foyer n'est visible que de ses membres (et de l'administrateur, qui voit
--   ainsi les demandes à ajouter au catalogue commun) ; jamais des visiteurs.
-- - Il peut appartenir à une famille du catalogue (« c'est une sorte de pâtes ») : il en
--   devient une variante, donc une recette de pâtes l'accepte en stock (voir 0017, 0104).
-- - Pas de synonyme automatique : les synonymes sont communs à tous (index unique), un nom
--   choisi par un foyer ne doit ni bloquer ni détourner la recherche des autres.
-- - Aucun prix ni valeur nutritionnelle : saisie du foyer ; aucune recette du catalogue ne
--   peut l'utiliser (seul l'administrateur l'ajoute au catalogue commun, par migration).
-- - Garde-fou : une ligne d'un foyer (stock, courses, prix, exclusions…) ne peut référencer
--   que le catalogue commun ou ses propres produits, quel que soit le chemin d'écriture.

alter table public.ingredients
  add column household_id uuid references public.households (id) on delete cascade,
  add column created_by uuid references auth.users (id) on delete set null;

create unique index ingredients_household_name
  on public.ingredients (household_id, public.normalize_alias(name))
  where household_id is not null;
create index ingredients_household_idx on public.ingredients (household_id)
  where household_id is not null;

-- Synonyme du nom : seulement pour le catalogue commun.
create or replace function public.ingredients_add_name_alias()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  if new.household_id is not null then
    return new;
  end if;
  insert into public.ingredient_aliases (alias_normalized, ingredient_id)
  values (public.normalize_alias(new.name), new.id)
  on conflict (alias_normalized) do nothing;
  return new;
end;
$$;

-- Visibilité : catalogue commun pour tous, produits d'un foyer pour ses membres.
drop policy ingredients_read on public.ingredients;
create policy ingredients_read on public.ingredients
  for select to authenticated
  using (
    household_id is null
    or household_id in (select public.my_household_ids())
    or (select public.is_app_admin())
  );
drop policy ingredients_select_anon on public.ingredients;
create policy ingredients_select_anon on public.ingredients
  for select to anon
  using (household_id is null);

-- Une ligne d'un foyer ne référence que le catalogue commun ou les produits de ce foyer.
create function public.ingredient_scope_check()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_owner uuid;
begin
  select i.household_id into v_owner from public.ingredients i where i.id = new.ingredient_id;
  if v_owner is not null and v_owner is distinct from new.household_id then
    raise exception 'Ingrédient inconnu.' using errcode = 'AP422';
  end if;
  return new;
end;
$$;
revoke all on function public.ingredient_scope_check() from public, anon, authenticated;

do $$
declare
  t text;
begin
  foreach t in array array['pantry_items', 'household_staples', 'shopping_extras',
    'shopping_checks', 'household_prices', 'household_exclusions', 'stock_movements']
  loop
    execute format(
      'create trigger %I before insert or update of ingredient_id, household_id on public.%I
         for each row when (new.ingredient_id is not null)
         execute function public.ingredient_scope_check()',
      t || '_ingredient_scope', t);
  end loop;
end;
$$;

-- Recettes : seulement des ingrédients du catalogue commun (ou du foyer de la recette).
create function public.recipe_ingredient_scope_check()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  if exists (
    select 1 from public.ingredients i, public.recipes r
    where i.id = new.ingredient_id and r.id = new.recipe_id
      and i.household_id is not null and i.household_id is distinct from r.household_id
  ) then
    raise exception 'Ingrédient inconnu.' using errcode = 'AP422';
  end if;
  return new;
end;
$$;
revoke all on function public.recipe_ingredient_scope_check() from public, anon, authenticated;
create trigger recipe_ingredients_scope
  before insert or update of ingredient_id, recipe_id on public.recipe_ingredients
  for each row execute function public.recipe_ingredient_scope_check();

-- Recherche d'un produit saisi : synonyme du catalogue commun, sinon produit d'un foyer de
-- l'utilisateur au même nom normalisé (visibilité par RLS : fonction appelée avec ses droits).
create or replace function public.resolve_ingredient(p_label text)
returns uuid
language sql
stable
set search_path = ''
as $$
  select coalesce(
    (select a.ingredient_id from public.ingredient_aliases a
     where a.alias_normalized = public.normalize_alias(p_label)),
    (select i.id from public.ingredients i
     where i.household_id is not null
       and public.normalize_alias(i.name) = public.normalize_alias(p_label)
     order by i.created_at limit 1)
  );
$$;

-- Familles proposées : les produits du catalogue commun qui ont des variantes.
create view public.ingredient_families
with (security_invoker = true) as
select p.id, p.name, p.category, p.default_dimension, p.variants_interchangeable
from public.ingredients p
where p.household_id is null
  and exists (select 1 from public.ingredients c where c.parent_id = p.id);
revoke all on public.ingredient_families from public, anon, authenticated;
grant select on public.ingredient_families to authenticated;

/**
 * Crée (ou retrouve) un produit du foyer. Renvoie l'identifiant du produit à utiliser :
 *   - le produit du catalogue commun si le nom (ou un synonyme) existe déjà ;
 *   - le produit du foyer de même nom s'il existe ;
 *   - sinon un nouveau produit du foyer, rattaché à la famille si elle est donnée (même
 *     rayon et même dimension que la famille), ou au rayon et à la dimension donnés.
 */
create function public.create_household_ingredient(
  p_household_id uuid,
  p_name text,
  p_family_id uuid,
  p_category text,
  p_dimension public.dimension
)
returns uuid
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_uid uuid := (select auth.uid());
  v_name text := btrim(regexp_replace(coalesce(p_name, ''), '\s+', ' ', 'g'));
  v_norm text;
  v_id uuid;
  v_family public.ingredients%rowtype;
  v_category text := p_category;
  v_dimension public.dimension := p_dimension;
begin
  if v_uid is null or not public.is_household_member(p_household_id) then
    raise exception 'Foyer inaccessible.' using errcode = '42501';
  end if;
  if char_length(v_name) < 2 or char_length(v_name) > 60 then
    raise exception 'Nom du produit : entre 2 et 60 caractères.' using errcode = 'AP422';
  end if;
  v_norm := public.normalize_alias(v_name);

  -- Déjà au catalogue commun (nom ou synonyme) : on l'utilise.
  select a.ingredient_id into v_id from public.ingredient_aliases a
  where a.alias_normalized = v_norm;
  if v_id is not null then
    return v_id;
  end if;
  -- Déjà créé par ce foyer.
  select i.id into v_id from public.ingredients i
  where i.household_id = p_household_id and public.normalize_alias(i.name) = v_norm;
  if v_id is not null then
    return v_id;
  end if;

  if p_family_id is not null then
    select * into v_family from public.ingredients f
    where f.id = p_family_id and f.household_id is null and f.parent_id is null
      and exists (select 1 from public.ingredients c where c.parent_id = f.id);
    if not found then
      raise exception 'Famille inconnue.' using errcode = 'AP422';
    end if;
    v_category := v_family.category;
    v_dimension := v_family.default_dimension;
  end if;
  if v_category is null or v_dimension is null then
    raise exception 'Choisis une famille, ou un rayon et une unité.' using errcode = 'AP422';
  end if;

  insert into public.ingredients (slug, name, category, default_dimension, is_validated,
    parent_id, household_id, created_by)
  values ('foyer-' || replace(gen_random_uuid()::text, '-', ''), v_name, v_category,
    v_dimension, false, p_family_id, p_household_id, v_uid)
  returning id into v_id;

  insert into public.ingredient_price_sources (ingredient_id, kind, tags, approximate)
  values (v_id, 'none', array[]::text[], false);

  return v_id;
end;
$$;
revoke all on function public.create_household_ingredient(uuid, text, uuid, text, public.dimension)
  from public, anon;
grant execute on function public.create_household_ingredient(uuid, text, uuid, text, public.dimension)
  to authenticated;
