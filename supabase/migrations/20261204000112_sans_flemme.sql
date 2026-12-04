-- 0112 — Fin des « recettes de la flemme » (0087 à 0091).
--
-- Les 41 recettes étiquetées « flemme » sont toutes aussi « express » (15 minutes au plus) :
-- l'étiquette faisait doublon. Elle est retirée, ainsi que le réglage « soirs flemme » du foyer
-- et sa fonction. Les recettes restent publiées, dans le filtre Express. Le rayon surgelés
-- (ingredients.is_frozen, 0087) est conservé.

update public.recipes set tags = array_remove(tags, 'flemme') where 'flemme' = any(tags);

drop function public.set_lazy_nights(uuid, smallint);

alter table public.household_food_profile drop column lazy_nights;

do $$
begin
  if exists (select 1 from public.recipes where 'flemme' = any(tags)) then
    raise exception 'Étiquette flemme encore présente.';
  end if;
end;
$$;
