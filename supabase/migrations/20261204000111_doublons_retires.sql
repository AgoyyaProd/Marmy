-- 0111 — Doublons du catalogue retirés (recherche : scripts/recettes-doublons.py).
--
-- Pour chaque plat présent deux ou trois fois, on garde la version la plus complète ou la plus
-- servie (et celle qui a une photo) ; les autres passent au statut archived (0109) :
--   - plus proposées (catalogue, menus, recherche : seules les recettes publiées le sont) ;
--   - toujours lisibles par les comptes connectés, pour les menus et l'historique où elles
--     figurent déjà ; plus visibles des visiteurs ni des moteurs de recherche.
-- Rien n'est effacé.

drop policy recipes_select on public.recipes;
create policy recipes_select on public.recipes
  for select to authenticated
  using (
    (household_id is null and status in ('published', 'archived'))
    or household_id in (select public.my_household_ids())
    or (select public.is_app_admin())
  );

update public.recipes set status = 'archived'
where household_id is null and status = 'published' and slug in (
  'tajine-poulet-carottes-pois-chiches',      -- gardé : tajine-poulet-pois-chiches-carottes
  'riz-saute-cantonais-oeufs-jambon',         -- gardé : riz-cantonais
  'riz-saute-restes-oeufs-jambon',            -- gardé : riz-cantonais
  'chili-con-carne-riz-une-cocotte',          -- gardé : chili-con-carne
  'hachis-parmentier-carottes-restes',        -- gardé : hachis-parmentier
  'porc-caramel-soja-riz-thai',               -- gardé : porc-caramel
  'boeuf-saute-gingembre-brocoli-riz',        -- gardé : boeuf-brocoli-saute
  'harira',                                   -- gardé : harira-express-lentilles-pois-chiches (photo)
  'soupe-thai-poulet-coco',                   -- gardé : soupe-thai-poulet-coco-nouilles (plat complet)
  'poulet-satay-haricots-verts-riz',          -- gardé : poulet-satay-cacahuete-carottes-riz
  'salade-piemontaise',                       -- gardé : salade-piemontaise-jambon-oeufs (plat complet)
  'falafels-four-pois-chiches-yaourt',        -- gardé : falafels-four
  'quesadillas-haricots-rouges-tomates-sechees', -- gardé : quesadillas-haricots-rouges
  'gratin-poireaux-mimolette-jambon'          -- gardé : gratin-poireaux-jambon
);

do $$
begin
  if (select count(*) from public.recipes where household_id is null and status = 'archived') <> 14 then
    raise exception 'Doublons : 14 recettes à retirer attendues.';
  end if;
  if (select count(*) from public.recipes where status = 'published' and slug in (
        'tajine-poulet-pois-chiches-carottes', 'riz-cantonais', 'chili-con-carne', 'hachis-parmentier',
        'porc-caramel', 'boeuf-brocoli-saute', 'harira-express-lentilles-pois-chiches',
        'soupe-thai-poulet-coco-nouilles', 'poulet-satay-cacahuete-carottes-riz',
        'salade-piemontaise-jambon-oeufs', 'falafels-four', 'quesadillas-haricots-rouges',
        'gratin-poireaux-jambon')) <> 13 then
    raise exception 'Doublons : une version gardée manque.';
  end if;
end;
$$;
