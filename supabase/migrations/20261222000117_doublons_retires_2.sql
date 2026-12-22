-- 0117 — Doublons du catalogue retirés, second tri (2026-12-22, validé par l'utilisateur).
--
-- Même règle que 0111 : la version gardée est la plus servie ou la plus complète ; les autres
-- passent au statut archived (plus proposées, toujours lisibles des comptes connectés pour les
-- menus où elles figurent). Les versions « de la veille » rejoignent leur plat d'origine, comme
-- le riz sauté aux restes en 0111. Rien n'est effacé.

update public.recipes set status = 'archived'
where household_id is null and status = 'published' and slug in (
  'bo-bun-boeuf',                          -- gardé : bo-bun-boeuf-nuoc-mam
  'soupe-nouilles-poulet-gingembre-soja',  -- gardé : soupe-poulet-nouilles-gingembre
  'nouilles-crevettes-gingembre-carottes', -- gardé : crevettes-sautees-ail-gingembre-nouilles
  'nouilles-tofu-champignons-soja',        -- gardé : tofu-champignons-poireaux-nouilles
  'crumble-pommes-avoine-leger',           -- gardés : crumble-pommes, crumble-pommes-abimees-avoine
  'tortilla-espagnole-pommes-de-terre',    -- gardé : tortilla-espagnole
  'salade-riz-lendemain-thon-oeufs'        -- gardé : salade-riz-thon
);

do $$
begin
  if (select count(*) from public.recipes where household_id is null and status = 'archived') <> 21 then
    raise exception 'Doublons : 21 recettes retirées attendues (14 + 7).';
  end if;
  if (select count(*) from public.recipes where status = 'published' and slug in (
        'bo-bun-boeuf-nuoc-mam', 'soupe-poulet-nouilles-gingembre',
        'crevettes-sautees-ail-gingembre-nouilles', 'tofu-champignons-poireaux-nouilles',
        'crumble-pommes', 'crumble-pommes-abimees-avoine', 'tortilla-espagnole',
        'salade-riz-thon')) <> 8 then
    raise exception 'Doublons : une version gardée manque.';
  end if;
end;
$$;
