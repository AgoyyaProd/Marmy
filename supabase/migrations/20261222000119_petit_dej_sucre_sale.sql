-- 0119 — Petit-déjeuner sucré, salé ou les deux.
--
-- Préférence du foyer pour les petits-déjeuners tirés au menu (0118) : 'both' (défaut),
-- 'sweet' ou 'savory'. Une recette de petit-déjeuner est salée si elle porte le tag « sale »,
-- sucrée sinon. Les petits-déjeuners salés du catalogue reçoivent ce tag.

alter table public.households
  add column breakfast_taste text not null default 'both'
    check (breakfast_taste in ('both', 'sweet', 'savory'));

grant update (breakfast_taste) on public.households to authenticated;

update public.recipes
set tags = array_append(tags, 'sale')
where slug in (
  'muffins-oeufs-jambon-legumes',
  'oeufs-brouilles-champignons-epinards-tartines',
  'oeufs-brouilles-tartines',
  'oeufs-coque-mouillettes',
  'pain-de-mie-maison',
  'tartines-avocat-oeuf',
  'toasts-oeufs-brouilles-saumon-fume',
  'wrap-oeufs-brouilles-epinards'
)
and not ('sale' = any(tags));

do $$
declare
  n integer;
begin
  select count(*) into n from public.recipes
  where 'sale' = any(tags) and 'petit-dejeuner' = any(tags);
  if n <> 8 then
    raise exception 'Attendu 8 petits-déjeuners salés, trouvé %', n;
  end if;
end;
$$;
