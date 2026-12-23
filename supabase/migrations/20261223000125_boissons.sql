-- 0125 — Boissons au menu.
--
-- Une troisième case à côté du petit-déjeuner et du dessert (0118) : la boisson (« mon:drink »),
-- tirée parmi les recettes taguées « boisson » (jus, smoothies, chocolat chaud…). Comme le
-- petit-déjeuner, une part par personne ; ce n'est pas un repas.

alter table public.households drop constraint households_meal_slots_check;
alter table public.households add constraint households_meal_slots_check check (
  cardinality(meal_slots) between 1 and 35
  and meal_slots <@ array[
    'mon:lunch', 'mon:dinner', 'tue:lunch', 'tue:dinner', 'wed:lunch', 'wed:dinner',
    'thu:lunch', 'thu:dinner', 'fri:lunch', 'fri:dinner', 'sat:lunch', 'sat:dinner',
    'sun:lunch', 'sun:dinner',
    'mon:breakfast', 'tue:breakfast', 'wed:breakfast', 'thu:breakfast', 'fri:breakfast',
    'sat:breakfast', 'sun:breakfast',
    'mon:drink', 'tue:drink', 'wed:drink', 'thu:drink', 'fri:drink', 'sat:drink', 'sun:drink',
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

alter table public.meal_plan_sides drop constraint meal_plan_sides_kind_check;
alter table public.meal_plan_sides add constraint meal_plan_sides_kind_check
  check (kind in ('breakfast', 'drink', 'dessert'));
