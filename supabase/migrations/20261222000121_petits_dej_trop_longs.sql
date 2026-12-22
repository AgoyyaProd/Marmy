-- 0121 — Petits-déjeuners du lot 28 (0120) trop longs pour un matin.
--
-- Quatre deviennent des plats (repas du midi ou du soir) : la galette complète, les huevos
-- rancheros, les œufs au plat aux haricots blancs et les œufs à la turque. Trois sont retirés
-- (archivés, comme les doublons de 0111) : le rösti et les œufs cocotte aux épinards, qui
-- referaient des plats existants (galettes de pommes de terre, œufs cocotte), et les muffins
-- courgette-feta, qui ne font pas un repas. Les recettes déjà au menu d'un foyer y restent.

update public.recipes
set tags = array_append(array_remove(array_remove(tags, 'petit-dejeuner'), 'sale'), 'plat')
where slug in (
  'galette-complete-sarrasin',
  'huevos-rancheros',
  'oeufs-plat-haricots-blancs-tomates-rotis',
  'oeufs-turque-yaourt-ail-paprika'
);

update public.recipes
set status = 'archived'
where slug in (
  'rosti-pommes-de-terre-oeuf-plat',
  'oeufs-cocotte-epinards-creme',
  'muffins-sales-courgette-feta'
);

do $$
begin
  if (select count(*) from public.recipes
      where 'plat' = any(tags) and not ('petit-dejeuner' = any(tags)) and slug in (
        'galette-complete-sarrasin', 'huevos-rancheros',
        'oeufs-plat-haricots-blancs-tomates-rotis', 'oeufs-turque-yaourt-ail-paprika')) <> 4
     or (select count(*) from public.recipes where status = 'archived' and slug in (
        'rosti-pommes-de-terre-oeuf-plat', 'oeufs-cocotte-epinards-creme',
        'muffins-sales-courgette-feta')) <> 3 then
    raise exception 'Petits-déjeuners trop longs : recettes introuvables.';
  end if;
end;
$$;
