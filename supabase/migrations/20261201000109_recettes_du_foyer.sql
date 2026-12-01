-- 0109 — Recettes du foyer : chaque membre peut créer, modifier et supprimer des recettes
-- visibles de son seul foyer (la lecture est déjà ouverte aux membres depuis 0008), avec une
-- photo facultative.
--
-- - Écriture uniquement par deux fonctions, en une transaction : save_household_recipe
--   (création ou modification : la recette, ses ingrédients et ses étapes sont remplacés
--   ensemble) et delete_household_recipe. Pas d'écriture directe : les tables restent
--   réservées à l'administrateur.
-- - Mêmes règles que le catalogue : une unité doit pouvoir se rapprocher du stock (trigger
--   recipe_ingredients_compute), un ingrédient est commun ou du même foyer (0105). Coût,
--   nutrition, allergènes, régimes et ustensiles sont calculés comme pour toute recette.
-- - Publiée dès l'enregistrement : proposée dans les menus du foyer, jamais aux autres ni aux
--   visiteurs (RLS de 0008 / 0082).
-- - Supprimer une recette déjà mise au menu ou cuisinée la retire (statut archived) au lieu de
--   l'effacer : l'historique des menus et le journal du stock la référencent.
-- - Photos : seau privé recipe-photos, chemin <foyer>/<recette>/<fichier>.webp (ou .jpg : Safari ne sait pas produire
--   du WebP), lisible et
--   modifiable par les seuls membres du foyer.

alter type public.recipe_status add value if not exists 'archived';

-- Suppression d'un foyer (compte supprimé) : ses recettes et ses menus partent ensemble ; les
-- cascades étant exécutées l'une après l'autre, la vérification « recette encore au menu » est
-- reportée à la fin de la transaction (une recette du catalogue reste protégée).
alter table public.meal_plan_entries
  alter constraint meal_plan_entries_recipe_id_fkey deferrable initially deferred;
alter table public.meal_cookings
  alter constraint meal_cookings_recipe_id_fkey deferrable initially deferred;
alter table public.meal_plan_sides
  alter constraint meal_plan_sides_recipe_id_fkey deferrable initially deferred;

alter table public.recipes
  add column created_by uuid references auth.users (id) on delete set null;

/** Type de plat proposé à la saisie (étiquettes du catalogue). */
create function public.household_recipe_dish_tags()
returns text[]
language sql
immutable
set search_path = ''
as $$ select array['plat', 'salade', 'soupe', 'dessert', 'petit-dejeuner'] $$;

create function public.save_household_recipe(
  p_household_id uuid,
  p_recipe_id uuid,
  p_recipe jsonb
)
returns uuid
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_uid uuid := (select auth.uid());
  v_existing public.recipes%rowtype;
  v_exists boolean;
  v_title text := btrim(regexp_replace(coalesce(p_recipe ->> 'title', ''), '\s+', ' ', 'g'));
  v_description text := nullif(btrim(coalesce(p_recipe ->> 'description', '')), '');
  v_dish text := p_recipe ->> 'dish';
  v_image text := nullif(p_recipe ->> 'image_path', '');
  v_ingredients jsonb := coalesce(p_recipe -> 'ingredients', '[]'::jsonb);
  v_steps jsonb := coalesce(p_recipe -> 'steps', '[]'::jsonb);
  v_servings int;
  v_prep int;
  v_cook int;
  v_rest int;
  i jsonb;
  v_pos int := 0;
  v_qty numeric;
  v_unit text;
  v_optional boolean;
  v_note text;
  v_step text;
begin
  if v_uid is null or not public.is_household_member(p_household_id) then
    raise exception 'Foyer inaccessible.' using errcode = '42501';
  end if;
  if p_recipe_id is null then
    raise exception 'Identifiant de recette manquant.' using errcode = 'AP422';
  end if;

  select * into v_existing from public.recipes r where r.id = p_recipe_id for update;
  v_exists := found;
  if v_exists and (v_existing.household_id is distinct from p_household_id
                or v_existing.status = 'archived') then
    raise exception 'Recette introuvable.' using errcode = 'AP404';
  end if;

  -- Champs simples.
  if char_length(v_title) < 3 or char_length(v_title) > 120 then
    raise exception 'Nom de la recette : entre 3 et 120 caractères.' using errcode = 'AP422';
  end if;
  if v_description is not null and char_length(v_description) > 500 then
    raise exception 'Description : 500 caractères au plus.' using errcode = 'AP422';
  end if;
  if v_dish is null or not (v_dish = any (public.household_recipe_dish_tags())) then
    raise exception 'Type de plat inconnu.' using errcode = 'AP422';
  end if;
  begin
    v_servings := (p_recipe ->> 'servings')::int;
    v_prep := coalesce((p_recipe ->> 'prep_minutes')::int, 0);
    v_cook := coalesce((p_recipe ->> 'cook_minutes')::int, 0);
    v_rest := coalesce((p_recipe ->> 'rest_minutes')::int, 0);
  exception when others then
    raise exception 'Portions et temps : des nombres entiers.' using errcode = 'AP422';
  end;
  if v_servings is null or v_servings not between 1 and 20 then
    raise exception 'Portions : entre 1 et 20.' using errcode = 'AP422';
  end if;
  if v_prep not between 0 and 600 or v_cook not between 0 and 1440 or v_rest not between 0 and 2880
     or v_prep + v_cook = 0 then
    raise exception 'Temps de préparation ou de cuisson invalide.' using errcode = 'AP422';
  end if;
  if v_image is not null and v_image !~ (
    '^' || p_household_id::text || '/' || p_recipe_id::text || '/[a-z0-9-]{8,64}\.(webp|jpg)$'
  ) then
    raise exception 'Photo invalide.' using errcode = 'AP422';
  end if;

  -- Listes.
  if jsonb_typeof(v_ingredients) <> 'array' or jsonb_array_length(v_ingredients) not between 1 and 40 then
    raise exception 'Entre 1 et 40 ingrédients.' using errcode = 'AP422';
  end if;
  if jsonb_typeof(v_steps) <> 'array' or jsonb_array_length(v_steps) not between 1 and 30 then
    raise exception 'Entre 1 et 30 étapes.' using errcode = 'AP422';
  end if;

  if v_exists then
    update public.recipes set
      title = v_title, description = v_description, servings = v_servings,
      prep_minutes = v_prep, cook_minutes = v_cook, rest_minutes = v_rest,
      tags = array[v_dish], image_path = v_image
    where id = p_recipe_id;
    delete from public.recipe_ingredients where recipe_id = p_recipe_id;
    delete from public.recipe_steps where recipe_id = p_recipe_id;
  else
    insert into public.recipes (id, household_id, slug, title, description, servings,
      prep_minutes, cook_minutes, rest_minutes, tags, status, source, image_path, created_by)
    values (p_recipe_id, p_household_id, 'foyer-' || replace(p_recipe_id::text, '-', ''),
      v_title, v_description, v_servings, v_prep, v_cook, v_rest, array[v_dish],
      'published', 'user', v_image, v_uid);
  end if;

  for i in select value from jsonb_array_elements(v_ingredients) loop
    v_optional := coalesce((i ->> 'is_optional')::boolean, false);
    v_unit := nullif(i ->> 'unit_code', '');
    v_note := nullif(btrim(coalesce(i ->> 'preparation_note', '')), '');
    begin
      v_qty := nullif(i ->> 'quantity', '')::numeric;
    exception when others then
      raise exception 'Quantité invalide.' using errcode = 'AP422';
    end;
    if (v_qty is null) <> (v_unit is null) then
      raise exception 'Une quantité va avec son unité.' using errcode = 'AP422';
    end if;
    if v_qty is null and not v_optional then
      raise exception 'Sans quantité, un ingrédient est « facultatif » (au goût).'
        using errcode = 'AP422';
    end if;
    if v_qty is not null and (v_qty <= 0 or v_qty > 100000) then
      raise exception 'Quantité invalide.' using errcode = 'AP422';
    end if;
    if v_note is not null and char_length(v_note) > 120 then
      raise exception 'Précision : 120 caractères au plus.' using errcode = 'AP422';
    end if;
    begin
      insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code,
        is_optional, preparation_note, position)
      values (p_recipe_id, (i ->> 'ingredient_id')::uuid, v_qty, v_unit, v_optional, v_note,
        v_pos);
    exception
      when unique_violation then
        raise exception 'Un ingrédient apparaît deux fois.' using errcode = 'AP422';
      when foreign_key_violation or invalid_text_representation then
        raise exception 'Ingrédient ou unité inconnu.' using errcode = 'AP422';
    end;
    v_pos := v_pos + 1;
  end loop;

  v_pos := 1;
  for v_step in select btrim(value) from jsonb_array_elements_text(v_steps) loop
    if char_length(v_step) < 3 or char_length(v_step) > 1000 then
      raise exception 'Chaque étape : entre 3 et 1000 caractères.' using errcode = 'AP422';
    end if;
    insert into public.recipe_steps (recipe_id, position, instruction)
    values (p_recipe_id, v_pos, v_step);
    v_pos := v_pos + 1;
  end loop;

  return p_recipe_id;
end;
$$;
revoke all on function public.save_household_recipe(uuid, uuid, jsonb) from public, anon;
grant execute on function public.save_household_recipe(uuid, uuid, jsonb) to authenticated;

/**
 * Supprime une recette du foyer. Déjà mise au menu ou cuisinée : retirée (archived), pour
 * garder l'historique. Renvoie {status: deleted|archived, image_path} : la photo d'une recette
 * effacée est à supprimer du stockage par l'appelant.
 */
create function public.delete_household_recipe(p_recipe_id uuid)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_recipe public.recipes%rowtype;
begin
  select * into v_recipe from public.recipes r where r.id = p_recipe_id for update;
  if not found or v_recipe.household_id is null
     or not public.is_household_member(v_recipe.household_id) then
    raise exception 'Recette introuvable.' using errcode = 'AP404';
  end if;
  if v_recipe.status = 'archived' then
    return jsonb_build_object('status', 'archived', 'image_path', null);
  end if;

  if exists (select 1 from public.meal_plan_entries e where e.recipe_id = p_recipe_id)
     or exists (select 1 from public.meal_cookings c where c.recipe_id = p_recipe_id)
     or exists (select 1 from public.meal_plan_sides s where s.recipe_id = p_recipe_id) then
    update public.recipes set status = 'archived' where id = p_recipe_id;
    return jsonb_build_object('status', 'archived', 'image_path', null);
  end if;

  delete from public.recipes where id = p_recipe_id;
  return jsonb_build_object('status', 'deleted', 'image_path', v_recipe.image_path);
end;
$$;
revoke all on function public.delete_household_recipe(uuid) from public, anon;
grant execute on function public.delete_household_recipe(uuid) to authenticated;
revoke all on function public.household_recipe_dish_tags() from public, anon;
grant execute on function public.household_recipe_dish_tags() to authenticated;

-- Photos des recettes du foyer.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('recipe-photos', 'recipe-photos', false, 2097152, array['image/webp', 'image/jpeg'])
on conflict (id) do nothing;

create policy recipe_photos_select on storage.objects
  for select to authenticated
  using (
    bucket_id = 'recipe-photos'
    and exists (
      select 1 from public.my_household_ids() h
      where h::text = (storage.foldername(name))[1]
    )
  );
create policy recipe_photos_insert on storage.objects
  for insert to authenticated
  with check (
    bucket_id = 'recipe-photos'
    and name ~ '^[0-9a-f-]{36}/[0-9a-f-]{36}/[a-z0-9-]{8,64}\.(webp|jpg)$'
    and exists (
      select 1 from public.my_household_ids() h
      where h::text = (storage.foldername(name))[1]
    )
  );
create policy recipe_photos_delete on storage.objects
  for delete to authenticated
  using (
    bucket_id = 'recipe-photos'
    and exists (
      select 1 from public.my_household_ids() h
      where h::text = (storage.foldername(name))[1]
    )
  );
