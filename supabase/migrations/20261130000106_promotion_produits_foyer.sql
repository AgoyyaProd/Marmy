-- 0106 — Passage d'un produit de foyer au catalogue commun.
--
-- Quand l'administrateur ajoute au catalogue commun un produit créé par des foyers (0105),
-- public.promote_household_ingredients(produit commun, produits des foyers) bascule leurs
-- données sur le produit commun : stock, prix, courses, exclusions (un produit de foyer n'est
-- jamais un produit de placard). Le produit du foyer est marqué fusionné (merged_into) et
-- disparaît de la saisie ; il reste en base parce que le journal des mouvements de stock
-- (immuable) le référence.
-- Appelée seulement depuis une migration (aucun droit pour les comptes de l'application).

alter table public.ingredients
  add column merged_into uuid references public.ingredients (id);

alter table public.ingredients
  add constraint ingredients_merged_household
    check (merged_into is null or household_id is not null);

-- Un produit fusionné ne se retrouve plus par son nom : c'est le produit commun qui répond.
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
     where i.household_id is not null and i.merged_into is null
       and public.normalize_alias(i.name) = public.normalize_alias(p_label)
     order by i.created_at limit 1)
  );
$$;

-- Création : un nom déjà fusionné renvoie le produit commun.
create or replace function public.create_household_ingredient(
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
  -- Déjà créé par ce foyer (ou passé depuis au catalogue commun : le produit commun).
  select coalesce(i.merged_into, i.id) into v_id from public.ingredients i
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

create function public.promote_household_ingredients(p_global uuid, p_private uuid[])
returns integer
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_global public.ingredients%rowtype;
  v_count integer;
  v_id uuid;
begin
  select * into v_global from public.ingredients where id = p_global;
  if not found or v_global.household_id is not null then
    raise exception 'Le produit cible doit être au catalogue commun.' using errcode = 'AP422';
  end if;
  if exists (
    select 1 from public.ingredients i
    where i.id = any (p_private) and (i.household_id is null or i.merged_into is not null)
  ) then
    raise exception 'Seuls des produits de foyer non fusionnés se promeuvent.' using errcode = 'AP422';
  end if;

  -- Un produit à la fois : deux produits d'un même foyer fusionnés dans le même produit
  -- commun ne doivent pas se heurter sur les clés (foyer, produit).
  foreach v_id in array p_private loop
    -- Stock : le lot change de produit, son historique (mouvements) reste tel quel.
    update public.pantry_items set ingredient_id = p_global where ingredient_id = v_id;

    -- Tables à clé (foyer, produit…) : on bascule, sauf si le foyer a déjà la ligne commune.
    update public.household_prices s set ingredient_id = p_global
    where s.ingredient_id = v_id
      and not exists (select 1 from public.household_prices t
                      where t.household_id = s.household_id and t.ingredient_id = p_global);
    delete from public.household_prices where ingredient_id = v_id;

    update public.shopping_checks s set ingredient_id = p_global
    where s.ingredient_id = v_id
      and not exists (select 1 from public.shopping_checks t
                      where t.household_id = s.household_id and t.week_start = s.week_start
                        and t.ingredient_id = p_global and t.dimension = s.dimension);
    delete from public.shopping_checks where ingredient_id = v_id;

    update public.household_exclusions s set ingredient_id = p_global
    where s.ingredient_id = v_id
      and not exists (select 1 from public.household_exclusions t
                      where t.household_id = s.household_id and t.ingredient_id = p_global);
    delete from public.household_exclusions where ingredient_id = v_id;

    update public.shopping_extras set ingredient_id = p_global where ingredient_id = v_id;
  end loop;

  update public.ingredients set merged_into = p_global where id = any (p_private);
  get diagnostics v_count = row_count;
  return v_count;
end;
$$;
revoke all on function public.promote_household_ingredients(uuid, uuid[])
  from public, anon, authenticated;
