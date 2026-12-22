-- 0118 — Petits-déjeuners et desserts au menu.
--
-- Semaine type : en plus des midis et des soirs, le foyer peut cocher des petits-déjeuners
-- (« sat:breakfast ») et des desserts (« sun:dessert »). Au moins un vrai repas reste exigé.
--
-- Au menu, ce ne sont pas des repas : ils ne comptent ni dans le nombre de repas ni dans les
-- restes. Ce sont des recettes « à côté » (0086) rattachées à un jour : planned_on + kind.
-- Elles passent donc déjà sur la liste de courses, dans le budget et se cuisinent comme les
-- autres recettes « à côté ». Une case (jour, petit-déj ou dessert) reçoit une recette au plus.
--
-- meal_extras_set : remplit des cases en une transaction (on retire la recette pas encore
-- cuisinée de la case, on met la nouvelle). Avec p_replace_week, toutes les cases pas encore
-- cuisinées de la semaine sont d'abord vidées (nouveau menu proposé). Une case déjà cuisinée
-- ne change pas : ignorée pour un nouveau menu, refusée (AP409) pour une case seule.
-- Droits de l'appelant (RLS de meal_plan_sides).

alter table public.households drop constraint households_meal_slots_check;
alter table public.households add constraint households_meal_slots_check check (
  cardinality(meal_slots) between 1 and 28
  and meal_slots <@ array[
    'mon:lunch', 'mon:dinner', 'tue:lunch', 'tue:dinner', 'wed:lunch', 'wed:dinner',
    'thu:lunch', 'thu:dinner', 'fri:lunch', 'fri:dinner', 'sat:lunch', 'sat:dinner',
    'sun:lunch', 'sun:dinner',
    'mon:breakfast', 'tue:breakfast', 'wed:breakfast', 'thu:breakfast', 'fri:breakfast',
    'sat:breakfast', 'sun:breakfast',
    'mon:dessert', 'tue:dessert', 'wed:dessert', 'thu:dessert', 'fri:dessert',
    'sat:dessert', 'sun:dessert'
  ]::text[]
  and meal_slots && array[
    'mon:lunch', 'mon:dinner', 'tue:lunch', 'tue:dinner', 'wed:lunch', 'wed:dinner',
    'thu:lunch', 'thu:dinner', 'fri:lunch', 'fri:dinner', 'sat:lunch', 'sat:dinner',
    'sun:lunch', 'sun:dinner'
  ]::text[]
  and public.text_array_is_distinct(meal_slots)
);

alter table public.meal_plan_sides
  add column planned_on date,
  add column kind text check (kind in ('breakfast', 'dessert')),
  add constraint meal_plan_sides_cell_pair check ((planned_on is null) = (kind is null)),
  add constraint meal_plan_sides_cell_in_week
    check (planned_on is null or planned_on between week_start and week_start + 6);

grant insert (planned_on, kind) on public.meal_plan_sides to authenticated;

create unique index meal_plan_sides_cell_uidx
  on public.meal_plan_sides (household_id, planned_on, kind)
  where planned_on is not null;

create function public.meal_extras_set(
  p_household_id uuid,
  p_week_start date,
  p_rows jsonb,
  p_replace_week boolean
)
returns integer
language plpgsql
security invoker
set search_path = ''
as $$
declare
  v_row jsonb;
  v_day date;
  v_kind text;
  v_count integer := 0;
begin
  if (select auth.uid()) is null or p_household_id is null
     or not public.is_household_member(p_household_id) then
    raise exception 'Foyer introuvable.' using errcode = 'AP404';
  end if;
  if p_week_start is null or extract(isodow from p_week_start) <> 1
     or jsonb_typeof(coalesce(p_rows, '[]'::jsonb)) <> 'array' then
    raise exception 'Donnée invalide.' using errcode = 'AP422';
  end if;

  if p_replace_week then
    delete from public.meal_plan_sides s
    where s.household_id = p_household_id and s.week_start = p_week_start
      and s.kind is not null and s.cooking_id is null;
  end if;

  for v_row in select * from jsonb_array_elements(coalesce(p_rows, '[]'::jsonb)) loop
    v_day := (v_row ->> 'planned_on')::date;
    v_kind := v_row ->> 'kind';
    if exists (
      select 1 from public.meal_plan_sides s
      where s.household_id = p_household_id and s.planned_on = v_day and s.kind = v_kind
        and s.cooking_id is not null
    ) then
      if p_replace_week then
        continue;
      end if;
      raise exception 'Cette recette est déjà marquée comme cuisinée.' using errcode = 'AP409';
    end if;
    delete from public.meal_plan_sides s
    where s.household_id = p_household_id and s.planned_on = v_day and s.kind = v_kind
      and s.cooking_id is null;
    insert into public.meal_plan_sides
      (household_id, week_start, recipe_id, servings, planned_on, kind, idempotency_key)
    values (
      p_household_id, p_week_start, (v_row ->> 'recipe_id')::uuid,
      (v_row ->> 'servings')::smallint, v_day, v_kind, gen_random_uuid()
    );
    v_count := v_count + 1;
  end loop;
  return v_count;
end;
$$;

revoke execute on function public.meal_extras_set(uuid, date, jsonb, boolean)
  from public, anon;
grant execute on function public.meal_extras_set(uuid, date, jsonb, boolean) to authenticated;
