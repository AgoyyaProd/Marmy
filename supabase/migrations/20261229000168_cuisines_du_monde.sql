-- 0168 — Place des cuisines du monde au menu.
--
-- Préférence du foyer : 'rare' (un plat du monde par menu au plus), 'some' (un repas sur
-- trois, défaut) ou 'often' (sans limite). Un plat du monde porte le tag « monde ». Depuis
-- que la durée maximum ne compte que la préparation, bien plus de plats du monde passent ;
-- le défaut « some » garde des menus surtout familiers.

alter table public.households
  add column world_cuisine text not null default 'some'
    check (world_cuisine in ('rare', 'some', 'often'));

grant update (world_cuisine) on public.households to authenticated;
