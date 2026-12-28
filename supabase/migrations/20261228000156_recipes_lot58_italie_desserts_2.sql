-- 0156 — Cinquante-huitième lot de recettes du catalogue (publiées et validées) :
-- Italie, trois desserts de plus, sans objectif de protéines (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot58.py depuis scripts/data/recipes-lot58.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 3 recettes, 16 lignes d'ingrédients, 15 étapes.

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('panna-cotta-vanille-coulis-framboise', 'Panna cotta à la vanille et coulis de framboises', 'La « crème cuite » du Piémont : une crème sucrée parfumée à la vanille, prise à la gélatine jusqu''à être tremblotante, servie bien froide sous un coulis de framboises acidulé.', 'Se garde 3 jours au réfrigérateur, filmée ; le coulis à part.', 6, 20, 5, array['dessert', 'monde']::text[]),
  ('affogato-glace-vanille-cafe', 'Affogato, glace à la vanille noyée de café', 'Le dessert minute des bars italiens : deux boules de glace à la vanille dans une coupe froide, sur lesquelles on verse un expresso brûlant au moment de servir. Quelques amaretti émiettés par-dessus, si on aime.', 'Se prépare au dernier moment ; ne se garde pas.', 4, 5, 5, array['dessert', 'express', 'monde']::text[]),
  ('bonet-piemontais-amaretti-cacao-caramel', 'Bonet piémontais au cacao, aux amaretti et au caramel', 'Le flan du Piémont, servi en fin de repas depuis des siècles : une crème cuite au bain-marie, au lait, aux œufs, au cacao, aux amaretti émiettés et au café, démoulée sur son caramel et coupée en tranches.', 'Se garde 3 jours au réfrigérateur, dans son moule.', 6, 25, 50, array['dessert', 'four', 'monde']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('panna-cotta-vanille-coulis-framboise', 'creme-liquide', 50, 'cl', false, null, 0),
  ('panna-cotta-vanille-coulis-framboise', 'sucre', 60, 'g', false, null, 1),
  ('panna-cotta-vanille-coulis-framboise', 'extrait-vanille', 1, 'tsp', false, null, 2),
  ('panna-cotta-vanille-coulis-framboise', 'gelatine', 6, 'g', false, 'soit 3 feuilles', 3),
  ('panna-cotta-vanille-coulis-framboise', 'framboise', 250, 'g', false, null, 4),
  ('panna-cotta-vanille-coulis-framboise', 'sucre-glace', 30, 'g', false, null, 5),
  ('panna-cotta-vanille-coulis-framboise', 'jus-citron', 1, 'tsp', false, null, 6),
  ('affogato-glace-vanille-cafe', 'glace-vanille', 400, 'g', false, 'deux boules par personne', 0),
  ('affogato-glace-vanille-cafe', 'cafe', 20, 'cl', false, 'quatre expressos', 1),
  ('affogato-glace-vanille-cafe', 'amaretti', 30, 'g', true, 'émiettés', 2),
  ('bonet-piemontais-amaretti-cacao-caramel', 'lait', 500, 'ml', false, null, 0),
  ('bonet-piemontais-amaretti-cacao-caramel', 'oeuf', 4, 'piece', false, null, 1),
  ('bonet-piemontais-amaretti-cacao-caramel', 'sucre', 150, 'g', false, 'dont 80 g pour le caramel', 2),
  ('bonet-piemontais-amaretti-cacao-caramel', 'cacao', 25, 'g', false, null, 3),
  ('bonet-piemontais-amaretti-cacao-caramel', 'amaretti', 100, 'g', false, null, 4),
  ('bonet-piemontais-amaretti-cacao-caramel', 'cafe', 5, 'cl', false, null, 5)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('panna-cotta-vanille-coulis-framboise', 1, 'Faire tremper la gélatine 10 minutes dans un bol d''eau froide, jusqu''à ce qu''elle soit molle.'),
  ('panna-cotta-vanille-coulis-framboise', 2, 'Chauffer la crème avec le sucre et la vanille jusqu''aux premiers frémissements, sans la laisser bouillir, puis retirer du feu.'),
  ('panna-cotta-vanille-coulis-framboise', 3, 'Essorer la gélatine entre les doigts et la faire fondre dans la crème chaude en remuant 1 minute.'),
  ('panna-cotta-vanille-coulis-framboise', 4, 'Répartir dans des verrines, laisser tiédir, puis garder au moins 4 heures au frais, jusqu''à ce que la crème soit prise et tremblotante.'),
  ('panna-cotta-vanille-coulis-framboise', 5, 'Mixer les framboises avec le sucre glace et le jus de citron, passer au tamis et napper les panna cotta au moment de servir.'),
  ('affogato-glace-vanille-cafe', 1, 'Mettre les coupes 10 minutes au congélateur, pour que la glace fonde moins vite.'),
  ('affogato-glace-vanille-cafe', 2, 'Préparer les expressos bien serrés, juste avant de servir.'),
  ('affogato-glace-vanille-cafe', 3, 'Déposer deux boules de glace dans chaque coupe froide.'),
  ('affogato-glace-vanille-cafe', 4, 'Verser un expresso brûlant sur chaque coupe, devant les convives.'),
  ('affogato-glace-vanille-cafe', 5, 'Parsemer d''amaretti émiettés, si on en met, et servir aussitôt à la cuillère.'),
  ('bonet-piemontais-amaretti-cacao-caramel', 1, 'Faire fondre une partie du sucre à sec dans une casserole, sans remuer, jusqu''à un caramel ambré, le verser dans un moule à cake et le faire tourner pour napper le fond ; le laisser durcir.'),
  ('bonet-piemontais-amaretti-cacao-caramel', 2, 'Préchauffer le four à 160 °C et chauffer le lait jusqu''aux premiers frémissements.'),
  ('bonet-piemontais-amaretti-cacao-caramel', 3, 'Fouetter les œufs avec le reste du sucre et le cacao, ajouter les amaretti finement émiettés et le café, puis verser le lait chaud en fouettant.'),
  ('bonet-piemontais-amaretti-cacao-caramel', 4, 'Verser sur le caramel et cuire au bain-marie 45 à 50 minutes, jusqu''à ce que la crème soit prise et qu''une lame en ressorte propre.'),
  ('bonet-piemontais-amaretti-cacao-caramel', 5, 'Laisser refroidir, garder au moins 4 heures au frais, puis démouler en passant une lame sur les bords et servir en tranches nappées de caramel.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('panna-cotta-vanille-coulis-framboise', 'affogato-glace-vanille-cafe', 'bonet-piemontais-amaretti-cacao-caramel')) <> 16 then
    raise exception 'Lignes d''ingrédients manquantes dans le cinquante-huitième lot de recettes.';
  end if;
end;
$$;

-- Temps d'attente (pousse, repos au frais), compté dans la durée totale.
update public.recipes r set rest_minutes = v.rest
from (values
  ('panna-cotta-vanille-coulis-framboise', 240),
  ('bonet-piemontais-amaretti-cacao-caramel', 240)
) as v(slug, rest)
where r.slug = v.slug;
