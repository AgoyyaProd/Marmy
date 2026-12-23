-- 0127 — Objectif « Manger plus léger ».
--
-- Oriente les menus (sans rien exclure) vers les plats moins caloriques par portion, surtout
-- s'ils sont riches en protéines, et éloigne les plus lourds. Les seuils sont dans le code
-- (domain/planning/generate.ts, LIGHT_KCAL) ; la base ne garde que le choix du foyer.

alter table public.household_food_profile drop constraint household_food_profile_objectives_check;
alter table public.household_food_profile add constraint household_food_profile_objectives_check
  check (objectives <@ array['manger_mieux', 'manger_leger', 'plus_legumes', 'decouvrir',
                             'moins_gaspiller', 'economiser', 'rapide']::text[]);
