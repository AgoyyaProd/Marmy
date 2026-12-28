-- 0165 — Recettes remises dans leur version d'origine : colombo de porc.
-- Fichier GÉNÉRÉ par scripts/generate-recipes-fix9.py depuis scripts/data/recipes-fix9.py.
-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite
-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.
-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.
-- 1 recettes, 13 lignes d'ingrédients, 5 étapes.

update public.recipes r set slug = v.slug, title = v.title, description = v.description,
  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,
  rest_minutes = v.rest, tags = v.tags
from (values
  ('colombo-porc-legumes-riz', 'colombo-porc-legumes-riz', 'Colombo de porc aux légumes, riz', 'Le colombo antillais : de l''épaule de porc marinée au citron vert, mijotée à la poudre à colombo avec de l''aubergine, de la christophine et des pommes de terre. Servi avec du riz.', 'Se garde 3 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.', 4, 25, 75, array['plat', 'mijote', 'monde', 'batch-cooking']::text[], 0)
) as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)
where r.slug = v.old_slug and r.household_id is null;

do $$
begin
  if (select count(*) from public.recipes where slug in ('colombo-porc-legumes-riz') and household_id is null) <> 1 then
    raise exception 'Recette à corriger introuvable.';
  end if;
end;
$$;

delete from public.recipe_ingredients ri using public.recipes r
where r.id = ri.recipe_id and r.household_id is null and r.slug in ('colombo-porc-legumes-riz');

delete from public.recipe_steps st using public.recipes r
where r.id = st.recipe_id and r.household_id is null and r.slug in ('colombo-porc-legumes-riz');

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('colombo-porc-legumes-riz', 'porc-epaule', 900, 'g', false, 'en cubes', 0),
  ('colombo-porc-legumes-riz', 'jus-citron-vert', 3, 'tbsp', false, null, 1),
  ('colombo-porc-legumes-riz', 'poudre-colombo', 15, 'g', false, null, 2),
  ('colombo-porc-legumes-riz', 'oignon', 2, 'piece', false, null, 3),
  ('colombo-porc-legumes-riz', 'ail', 4, 'piece', false, null, 4),
  ('colombo-porc-legumes-riz', 'thym', 2, 'g', false, null, 5),
  ('colombo-porc-legumes-riz', 'piment', 1, 'g', true, null, 6),
  ('colombo-porc-legumes-riz', 'aubergine', 1, 'piece', false, null, 7),
  ('colombo-porc-legumes-riz', 'christophine', 1, 'piece', false, null, 8),
  ('colombo-porc-legumes-riz', 'pomme-de-terre', 300, 'g', false, null, 9),
  ('colombo-porc-legumes-riz', 'huile-tournesol', 2, 'tbsp', false, null, 10),
  ('colombo-porc-legumes-riz', 'eau', 500, 'ml', false, null, 11),
  ('colombo-porc-legumes-riz', 'riz', 300, 'g', false, null, 12)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe and r.household_id is null
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('colombo-porc-legumes-riz', 1, 'Mariner le porc avec le jus de citron vert, l''ail pilé, le thym et du sel, 20 minutes.'),
  ('colombo-porc-legumes-riz', 2, 'Dorer le porc égoutté dans l''huile, 8 minutes, puis ajouter les oignons émincés et la poudre à colombo, et cuire 3 minutes.'),
  ('colombo-porc-legumes-riz', 3, 'Verser la marinade et l''eau, couvrir et mijoter 40 minutes.'),
  ('colombo-porc-legumes-riz', 4, 'Ajouter l''aubergine, la christophine épluchée et les pommes de terre en cubes, et cuire 25 minutes, jusqu''à ce que les légumes soient fondants.'),
  ('colombo-porc-legumes-riz', 5, 'Cuire le riz et servir le colombo avec le piment à part.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe and r.household_id is null;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.household_id is null and r.slug in ('colombo-porc-legumes-riz')) <> 13
    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id
      where r.household_id is null and r.slug in ('colombo-porc-legumes-riz')) <> 5 then
    raise exception 'Lignes manquantes dans la correction de recettes.';
  end if;
end;
$$;
