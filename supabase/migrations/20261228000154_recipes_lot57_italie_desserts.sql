-- 0154 — Cinquante-septième lot de recettes du catalogue (publiées et validées) :
-- Italie, douze desserts, sans objectif de protéines (calcul Ciqual).
-- Fichier GÉNÉRÉ par scripts/generate-recipes-lot57.py depuis scripts/data/recipes-lot57.py.
-- Recettes originales (D7). Ne jamais éditer une fois appliqué.
-- 12 recettes, 97 lignes d'ingrédients, 60 étapes.

insert into public.recipes (slug, title, description, storage_note, servings, prep_minutes,
  cook_minutes, tags, status, source, source_ref, validated_at)
select v.slug, v.title, v.description, v.storage, v.servings, v.prep, v.cook, v.tags,
  'published', 'curated', 'Marmy — recette originale', now()
from (values
  ('tiramisu-fraises-biscuits-cuillere-maison', 'Tiramisu aux fraises et aux biscuits à la cuillère maison', 'Le tiramisu de printemps des familles italiennes, sans café : des biscuits à la cuillère maison imbibés de jus d''orange, en couches avec une crème légère au mascarpone et aux œufs et des fraises fraîches, à laisser prendre une nuit au frais. Le jus d''orange remplace le café, absent du catalogue.', 'Se garde 2 jours au réfrigérateur ; les œufs sont crus, à préparer avec des œufs très frais.', 8, 45, 12, array['dessert', 'four', 'monde']::text[]),
  ('torta-caprese-chocolat-amandes', 'Torta caprese, gâteau au chocolat et aux amandes sans farine', 'Le gâteau de l''île de Capri, né, dit-on, d''un oubli de farine : un fondant dense au chocolat noir, au beurre et à la poudre d''amande, croustillant sur le dessus et moelleux à cœur, simplement saupoudré de sucre glace.', 'Se garde 4 jours à température ambiante, sous une cloche ; meilleur le lendemain.', 8, 20, 40, array['dessert', 'four', 'monde']::text[]),
  ('cantucci-amandes-orange', 'Cantucci, biscuits croquants de Toscane aux amandes et à l''orange', 'Les biscuits de Prato qu''on trempe dans le vin doux en fin de repas : une pâte simple aux œufs, au sucre et au zeste d''orange, pleine d''amandes entières, cuite en boudins, tranchée puis recuite jusqu''à être bien croquante.', 'Se gardent 3 semaines dans une boîte hermétique.', 12, 20, 40, array['dessert', 'four', 'monde']::text[]),
  ('crostata-confiture-abricot-pate-frolla', 'Crostata à la confiture d''abricot, pâte sablée au citron', 'La tarte du goûter des grands-mères italiennes : une pâte sablée au beurre et au zeste de citron garnie d''une épaisse couche de confiture et couverte d''un croisillon de pâte, cuite jusqu''à ce que la confiture bouillonne.', 'Se garde 4 jours à température ambiante, couverte.', 8, 30, 35, array['dessert', 'four', 'monde']::text[]),
  ('torta-ricotta-citron', 'Torta di ricotta, gâteau italien à la ricotta et au citron', 'Le « cheesecake » romain, plus léger que l''américain : une crème de ricotta, d''œufs, de sucre et de zeste de citron, à peine liée de farine, cuite jusqu''à être dorée et tremblotante, servie froide.', 'Se garde 3 jours au réfrigérateur.', 8, 15, 50, array['dessert', 'four', 'monde']::text[]),
  ('zabaione-vin-blanc-fraises', 'Zabaione au vin blanc et aux fraises', 'La crème mousseuse des trattorias, fouettée minute au bain-marie : des jaunes d''œufs et du sucre montés avec du vin jusqu''à devenir une mousse tiède et légère, versée sur des fraises. Le vin blanc remplace le marsala.', 'Se sert tout de suite ; il retombe en refroidissant.', 4, 15, 10, array['dessert', 'monde']::text[]),
  ('torta-della-nonna-creme-citron-amandes', 'Torta della nonna, tarte à la crème pâtissière au citron et aux amandes', 'La « tarte de la grand-mère » des pâtisseries toscanes : deux couches de pâte sablée enfermant une crème pâtissière parfumée au citron, couverte d''amandes effilées et de sucre glace. Les amandes remplacent les pignons.', 'Se garde 3 jours au réfrigérateur.', 8, 40, 40, array['dessert', 'four', 'monde']::text[]),
  ('sbrisolona-amandes-farine-mais', 'Sbrisolona, grand sablé de Mantoue aux amandes et à la farine de maïs', 'Le gâteau « qui s''émiette » de Mantoue, qu''on casse à la main au milieu de la table : une pâte grumeleuse de farine de blé et de maïs, de beurre, de sucre et d''amandes, cuite jusqu''à être dorée et très croquante.', 'Se garde 2 semaines dans une boîte hermétique.', 10, 15, 40, array['dessert', 'four', 'monde']::text[]),
  ('semifreddo-miel-amandes-caramelisees', 'Semifreddo au miel et aux amandes caramélisées', 'La glace « à moitié froide » des fins de repas italiens, qu''on fait sans sorbetière : une mousse de crème fouettée, de jaunes battus et de miel, mêlée d''amandes caramélisées concassées, prise au congélateur et servie en tranches.', 'Se garde 1 mois au congélateur, bien filmé.', 8, 30, 10, array['dessert', 'sans-cuisson', 'monde']::text[]),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'Pesche ripiene, pêches farcies aux amandes et au cacao', 'Le dessert d''été du Piémont : des demi-pêches creusées, garnies d''une farce de leur chair, de poudre d''amande, de cacao, de sucre et de jaune d''œuf, rôties au four au vin blanc jusqu''à être fondantes. La poudre d''amande remplace les amaretti. Avec du yaourt.', 'Se gardent 2 jours au réfrigérateur ; se mangent aussi froides.', 4, 20, 35, array['dessert', 'four', 'monde']::text[]),
  ('torta-di-riso-bolognaise-amandes-citron', 'Torta di riso, gâteau de riz bolonais aux amandes et au citron', 'Le gâteau des fêtes de Bologne, qu''on prépare pour la Fête-Dieu : un riz cuit lentement dans le lait sucré, mêlé d''œufs, d''amandes hachées et de zeste de citron, cuit au four jusqu''à être doré, puis coupé en losanges.', 'Se garde 4 jours au réfrigérateur ; meilleur le lendemain.', 8, 20, 75, array['dessert', 'four', 'monde']::text[]),
  ('castagnaccio-farine-chataigne-raisins-noix', 'Castagnaccio, galette toscane à la farine de châtaigne, aux raisins et aux noix', 'Le gâteau d''automne des montagnes de Toscane, sans sucre ajouté ni œuf : une pâte fine de farine de châtaigne, d''eau et d''huile d''olive, parsemée de raisins secs et de noix, cuite jusqu''à ce que le dessus se craquelle. Les noix remplacent les pignons ; le romarin, absent du catalogue, est laissé de côté. Avec du yaourt au miel.', 'Se garde 3 jours à température ambiante, couvert.', 8, 15, 35, array['dessert', 'four', 'monde']::text[])
) as v(slug, title, description, storage, servings, prep, cook, tags);

insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,
  preparation_note, position)
select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos
from (values
  ('tiramisu-fraises-biscuits-cuillere-maison', 'oeuf', 7, 'piece', false, 'dont 3 pour les biscuits', 0),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'sucre', 170, 'g', false, 'dont 90 g pour les biscuits', 1),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'farine', 90, 'g', false, null, 2),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'sucre-glace', 20, 'g', false, null, 3),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'mascarpone', 500, 'g', false, null, 4),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'fraise', 600, 'g', false, null, 5),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'jus-orange', 200, 'ml', false, null, 6),
  ('tiramisu-fraises-biscuits-cuillere-maison', 'cacao', 5, 'g', false, null, 7),
  ('torta-caprese-chocolat-amandes', 'chocolat-noir', 200, 'g', false, null, 0),
  ('torta-caprese-chocolat-amandes', 'beurre', 150, 'g', false, null, 1),
  ('torta-caprese-chocolat-amandes', 'sucre', 150, 'g', false, null, 2),
  ('torta-caprese-chocolat-amandes', 'oeuf', 5, 'piece', false, null, 3),
  ('torta-caprese-chocolat-amandes', 'poudre-amande', 200, 'g', false, null, 4),
  ('torta-caprese-chocolat-amandes', 'sucre-glace', 15, 'g', false, null, 5),
  ('torta-caprese-chocolat-amandes', 'sel', 1, 'g', false, null, 6),
  ('cantucci-amandes-orange', 'farine', 250, 'g', false, null, 0),
  ('cantucci-amandes-orange', 'sucre', 160, 'g', false, null, 1),
  ('cantucci-amandes-orange', 'oeuf', 2, 'piece', false, 'dont 1 jaune pour dorer', 2),
  ('cantucci-amandes-orange', 'beurre', 30, 'g', false, 'fondu', 3),
  ('cantucci-amandes-orange', 'levure-chimique', 5, 'g', false, null, 4),
  ('cantucci-amandes-orange', 'amande', 150, 'g', false, 'entières', 5),
  ('cantucci-amandes-orange', 'orange', 1, 'piece', false, 'le zeste', 6),
  ('cantucci-amandes-orange', 'sel', 1, 'g', false, null, 7),
  ('crostata-confiture-abricot-pate-frolla', 'farine', 300, 'g', false, null, 0),
  ('crostata-confiture-abricot-pate-frolla', 'beurre', 150, 'g', false, 'froid', 1),
  ('crostata-confiture-abricot-pate-frolla', 'sucre', 100, 'g', false, null, 2),
  ('crostata-confiture-abricot-pate-frolla', 'oeuf', 2, 'piece', false, null, 3),
  ('crostata-confiture-abricot-pate-frolla', 'citron', 1, 'piece', false, 'le zeste', 4),
  ('crostata-confiture-abricot-pate-frolla', 'levure-chimique', 4, 'g', false, null, 5),
  ('crostata-confiture-abricot-pate-frolla', 'confiture-abricot', 380, 'g', false, null, 6),
  ('crostata-confiture-abricot-pate-frolla', 'sucre-glace', 10, 'g', false, null, 7),
  ('torta-ricotta-citron', 'ricotta', 750, 'g', false, null, 0),
  ('torta-ricotta-citron', 'sucre', 130, 'g', false, null, 1),
  ('torta-ricotta-citron', 'oeuf', 4, 'piece', false, null, 2),
  ('torta-ricotta-citron', 'farine', 30, 'g', false, null, 3),
  ('torta-ricotta-citron', 'citron', 1, 'piece', false, 'le zeste', 4),
  ('torta-ricotta-citron', 'jus-citron', 2, 'tbsp', false, null, 5),
  ('torta-ricotta-citron', 'extrait-vanille', 1, 'tsp', false, null, 6),
  ('torta-ricotta-citron', 'beurre', 10, 'g', false, null, 7),
  ('torta-ricotta-citron', 'sucre-glace', 15, 'g', false, null, 8),
  ('zabaione-vin-blanc-fraises', 'oeuf', 4, 'piece', false, 'les jaunes', 0),
  ('zabaione-vin-blanc-fraises', 'sucre', 70, 'g', false, null, 1),
  ('zabaione-vin-blanc-fraises', 'vin-blanc', 100, 'ml', false, null, 2),
  ('zabaione-vin-blanc-fraises', 'fraise', 400, 'g', false, null, 3),
  ('zabaione-vin-blanc-fraises', 'sucre-glace', 10, 'g', false, null, 4),
  ('zabaione-vin-blanc-fraises', 'jus-citron', 1, 'tbsp', false, null, 5),
  ('torta-della-nonna-creme-citron-amandes', 'farine', 340, 'g', false, 'dont 40 g pour la crème', 0),
  ('torta-della-nonna-creme-citron-amandes', 'beurre', 150, 'g', false, 'froid', 1),
  ('torta-della-nonna-creme-citron-amandes', 'sucre', 200, 'g', false, 'dont 100 g pour la crème', 2),
  ('torta-della-nonna-creme-citron-amandes', 'oeuf', 5, 'piece', false, 'dont 3 jaunes pour la crème', 3),
  ('torta-della-nonna-creme-citron-amandes', 'lait', 500, 'ml', false, null, 4),
  ('torta-della-nonna-creme-citron-amandes', 'citron', 1, 'piece', false, 'le zeste', 5),
  ('torta-della-nonna-creme-citron-amandes', 'levure-chimique', 4, 'g', false, null, 6),
  ('torta-della-nonna-creme-citron-amandes', 'amande', 40, 'g', false, 'effilées', 7),
  ('torta-della-nonna-creme-citron-amandes', 'sucre-glace', 15, 'g', false, null, 8),
  ('sbrisolona-amandes-farine-mais', 'farine', 120, 'g', false, null, 0),
  ('sbrisolona-amandes-farine-mais', 'farine-mais', 120, 'g', false, null, 1),
  ('sbrisolona-amandes-farine-mais', 'amande', 150, 'g', false, 'dont 30 g entières pour le dessus', 2),
  ('sbrisolona-amandes-farine-mais', 'sucre', 120, 'g', false, null, 3),
  ('sbrisolona-amandes-farine-mais', 'beurre', 130, 'g', false, 'mou', 4),
  ('sbrisolona-amandes-farine-mais', 'oeuf', 1, 'piece', false, 'le jaune', 5),
  ('sbrisolona-amandes-farine-mais', 'citron', 1, 'piece', false, 'le zeste', 6),
  ('sbrisolona-amandes-farine-mais', 'sel', 1, 'g', false, null, 7),
  ('semifreddo-miel-amandes-caramelisees', 'creme-liquide', 40, 'cl', false, 'bien froide', 0),
  ('semifreddo-miel-amandes-caramelisees', 'oeuf', 4, 'piece', false, null, 1),
  ('semifreddo-miel-amandes-caramelisees', 'miel', 90, 'g', false, null, 2),
  ('semifreddo-miel-amandes-caramelisees', 'sucre', 70, 'g', false, 'dont 40 g pour les amandes', 3),
  ('semifreddo-miel-amandes-caramelisees', 'amande', 100, 'g', false, null, 4),
  ('semifreddo-miel-amandes-caramelisees', 'extrait-vanille', 1, 'tsp', false, null, 5),
  ('semifreddo-miel-amandes-caramelisees', 'confiture-cerise', 100, 'g', false, null, 6),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'peche', 4, 'piece', false, 'bien mûres', 0),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'poudre-amande', 70, 'g', false, null, 1),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'cacao', 10, 'g', false, null, 2),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'sucre', 40, 'g', false, null, 3),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'oeuf', 1, 'piece', false, 'le jaune', 4),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'beurre', 20, 'g', false, null, 5),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'vin-blanc', 100, 'ml', false, null, 6),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'amande', 20, 'g', false, 'effilées', 7),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 'yaourt', 4, 'piece', false, null, 8),
  ('torta-di-riso-bolognaise-amandes-citron', 'riz-rond', 200, 'g', false, null, 0),
  ('torta-di-riso-bolognaise-amandes-citron', 'lait', 1000, 'ml', false, null, 1),
  ('torta-di-riso-bolognaise-amandes-citron', 'sucre', 150, 'g', false, null, 2),
  ('torta-di-riso-bolognaise-amandes-citron', 'oeuf', 4, 'piece', false, null, 3),
  ('torta-di-riso-bolognaise-amandes-citron', 'amande', 80, 'g', false, null, 4),
  ('torta-di-riso-bolognaise-amandes-citron', 'citron', 1, 'piece', false, 'le zeste', 5),
  ('torta-di-riso-bolognaise-amandes-citron', 'beurre', 20, 'g', false, null, 6),
  ('torta-di-riso-bolognaise-amandes-citron', 'extrait-vanille', 1, 'tsp', false, null, 7),
  ('torta-di-riso-bolognaise-amandes-citron', 'sel', 1, 'g', false, null, 8),
  ('castagnaccio-farine-chataigne-raisins-noix', 'farine-chataigne', 300, 'g', false, null, 0),
  ('castagnaccio-farine-chataigne-raisins-noix', 'eau', 400, 'ml', false, null, 1),
  ('castagnaccio-farine-chataigne-raisins-noix', 'huile-olive', 4, 'tbsp', false, null, 2),
  ('castagnaccio-farine-chataigne-raisins-noix', 'raisin-sec', 60, 'g', false, null, 3),
  ('castagnaccio-farine-chataigne-raisins-noix', 'noix', 50, 'g', false, null, 4),
  ('castagnaccio-farine-chataigne-raisins-noix', 'orange', 1, 'piece', false, 'le zeste', 5),
  ('castagnaccio-farine-chataigne-raisins-noix', 'sel', 1, 'g', false, null, 6),
  ('castagnaccio-farine-chataigne-raisins-noix', 'yaourt', 4, 'piece', false, null, 7),
  ('castagnaccio-farine-chataigne-raisins-noix', 'miel', 2, 'tbsp', false, null, 8)
) as v(recipe, ingredient, qty, unit, optional, note, pos)
join public.recipes r on r.slug = v.recipe
join public.ingredients i on i.slug = v.ingredient;

insert into public.recipe_steps (recipe_id, position, instruction)
select r.id, v.pos, v.instruction
from (values
  ('tiramisu-fraises-biscuits-cuillere-maison', 1, 'Préchauffer le four à 180 °C ; fouetter trois blancs en neige avec une partie du sucre, incorporer trois jaunes puis la farine, et dresser des bâtonnets sur une plaque, saupoudrés de sucre glace ; cuire 10 à 12 minutes, jusqu''à ce qu''ils soient blonds.'),
  ('tiramisu-fraises-biscuits-cuillere-maison', 2, 'Fouetter les quatre jaunes restants avec le reste du sucre, 4 minutes, jusqu''à ce qu''ils blanchissent, puis ajouter le mascarpone et fouetter jusqu''à une crème lisse.'),
  ('tiramisu-fraises-biscuits-cuillere-maison', 3, 'Monter les quatre blancs restants en neige et les incorporer délicatement à la crème.'),
  ('tiramisu-fraises-biscuits-cuillere-maison', 4, 'Tremper rapidement les biscuits dans le jus d''orange, et monter dans un plat des couches de biscuits, de fraises en morceaux et de crème, en finissant par la crème.'),
  ('tiramisu-fraises-biscuits-cuillere-maison', 5, 'Garder au moins 6 heures au frais, puis décorer de fraises et saupoudrer de cacao avant de servir.'),
  ('torta-caprese-chocolat-amandes', 1, 'Préchauffer le four à 170 °C et chemiser un moule de 22 cm.'),
  ('torta-caprese-chocolat-amandes', 2, 'Faire fondre le chocolat et le beurre ensemble à feu très doux, puis laisser tiédir.'),
  ('torta-caprese-chocolat-amandes', 3, 'Fouetter les jaunes avec le sucre, 3 minutes, puis ajouter le chocolat fondu et la poudre d''amande.'),
  ('torta-caprese-chocolat-amandes', 4, 'Monter les blancs en neige avec le sel et les incorporer délicatement en trois fois.'),
  ('torta-caprese-chocolat-amandes', 5, 'Cuire 35 à 40 minutes, jusqu''à ce que le dessus soit craquelé et le centre encore un peu humide, laisser refroidir et saupoudrer de sucre glace.'),
  ('cantucci-amandes-orange', 1, 'Préchauffer le four à 180 °C ; mélanger la farine, le sucre, la levure, le sel et le zeste.'),
  ('cantucci-amandes-orange', 2, 'Ajouter les œufs entiers moins un jaune et le beurre fondu, puis les amandes, et pétrir brièvement jusqu''à une pâte collante.'),
  ('cantucci-amandes-orange', 3, 'Façonner deux boudins aplatis sur une plaque, les dorer au jaune et cuire 25 minutes, jusqu''à ce qu''ils soient dorés.'),
  ('cantucci-amandes-orange', 4, 'Laisser tiédir 10 minutes, puis les couper en biais en tranches épaisses au couteau-scie.'),
  ('cantucci-amandes-orange', 5, 'Recuire les tranches à plat 12 à 15 minutes à 160 °C, jusqu''à ce qu''elles soient sèches et dorées, puis les laisser refroidir.'),
  ('crostata-confiture-abricot-pate-frolla', 1, 'Sabler la farine, la levure et le beurre froid, ajouter le sucre, le zeste et les œufs, et rassembler en boule sans trop travailler ; garder 30 minutes au frais.'),
  ('crostata-confiture-abricot-pate-frolla', 2, 'Préchauffer le four à 180 °C ; étaler les deux tiers de la pâte et en foncer un moule.'),
  ('crostata-confiture-abricot-pate-frolla', 3, 'Étaler la confiture sur le fond.'),
  ('crostata-confiture-abricot-pate-frolla', 4, 'Découper le reste de pâte en bandes et les poser en croisillon sur la confiture, en soudant les bords.'),
  ('crostata-confiture-abricot-pate-frolla', 5, 'Cuire 30 à 35 minutes, jusqu''à ce que la pâte soit dorée, laisser refroidir et saupoudrer de sucre glace sur les bords.'),
  ('torta-ricotta-citron', 1, 'Préchauffer le four à 170 °C, beurrer et fariner un moule de 22 cm ; égoutter la ricotta 15 minutes.'),
  ('torta-ricotta-citron', 2, 'Fouetter la ricotta avec le sucre, jusqu''à ce qu''elle soit lisse.'),
  ('torta-ricotta-citron', 3, 'Ajouter les œufs un à un, puis la farine, le zeste, le jus de citron et la vanille.'),
  ('torta-ricotta-citron', 4, 'Verser dans le moule et cuire 45 à 50 minutes, jusqu''à ce que le dessus soit doré et le centre encore légèrement tremblotant.'),
  ('torta-ricotta-citron', 5, 'Laisser refroidir dans le four entrouvert, puis garder 2 heures au frais et saupoudrer de sucre glace.'),
  ('zabaione-vin-blanc-fraises', 1, 'Couper les fraises et les mélanger avec le sucre glace et le jus de citron.'),
  ('zabaione-vin-blanc-fraises', 2, 'Fouetter les jaunes et le sucre dans un saladier, 2 minutes, jusqu''à ce qu''ils blanchissent.'),
  ('zabaione-vin-blanc-fraises', 3, 'Poser le saladier sur une casserole d''eau frémissante et ajouter le vin petit à petit en fouettant sans arrêt.'),
  ('zabaione-vin-blanc-fraises', 4, 'Fouetter 8 minutes, jusqu''à ce que la crème triple de volume, soit mousseuse et laisse un ruban.'),
  ('zabaione-vin-blanc-fraises', 5, 'Répartir les fraises dans des coupes et verser le zabaione tiède par-dessus ; servir aussitôt.'),
  ('torta-della-nonna-creme-citron-amandes', 1, 'Sabler la plus grande partie de la farine avec le beurre et la levure, ajouter une partie du sucre et deux œufs, rassembler et garder 30 minutes au frais.'),
  ('torta-della-nonna-creme-citron-amandes', 2, 'Chauffer le lait avec le zeste ; fouetter les trois jaunes avec le reste du sucre et de la farine, verser le lait chaud dessus, et cuire 3 minutes en fouettant, jusqu''à ce que la crème épaississe ; la laisser refroidir filmée au contact.'),
  ('torta-della-nonna-creme-citron-amandes', 3, 'Préchauffer le four à 170 °C ; foncer un moule avec un peu plus de la moitié de la pâte et le garnir de crème.'),
  ('torta-della-nonna-creme-citron-amandes', 4, 'Couvrir du reste de pâte étalée, souder les bords, piquer et parsemer d''amandes.'),
  ('torta-della-nonna-creme-citron-amandes', 5, 'Cuire 40 minutes, jusqu''à ce que la tarte soit bien dorée, laisser refroidir et saupoudrer de sucre glace.'),
  ('sbrisolona-amandes-farine-mais', 1, 'Préchauffer le four à 180 °C et beurrer un moule de 26 cm.'),
  ('sbrisolona-amandes-farine-mais', 2, 'Hacher grossièrement la plus grande partie des amandes et les mélanger avec les deux farines, le sucre, le sel et le zeste.'),
  ('sbrisolona-amandes-farine-mais', 3, 'Ajouter le beurre en morceaux et le jaune, et émietter du bout des doigts jusqu''à de gros grumeaux, sans former de boule.'),
  ('sbrisolona-amandes-farine-mais', 4, 'Répartir les miettes dans le moule sans tasser et parsemer des amandes entières.'),
  ('sbrisolona-amandes-farine-mais', 5, 'Cuire 35 à 40 minutes, jusqu''à ce qu''elle soit bien dorée, et la laisser refroidir avant de la casser en morceaux.'),
  ('semifreddo-miel-amandes-caramelisees', 1, 'Caraméliser les amandes avec une partie du sucre dans une poêle, 5 minutes, jusqu''à ce qu''elles soient dorées et enrobées, puis les étaler, les laisser refroidir et les concasser.'),
  ('semifreddo-miel-amandes-caramelisees', 2, 'Fouetter les jaunes avec le miel au bain-marie, 4 minutes, jusqu''à ce qu''ils épaississent, puis les laisser refroidir.'),
  ('semifreddo-miel-amandes-caramelisees', 3, 'Monter la crème bien froide avec la vanille, et les blancs en neige avec le reste du sucre.'),
  ('semifreddo-miel-amandes-caramelisees', 4, 'Incorporer la crème aux jaunes, puis les blancs et les amandes, et verser dans un moule à cake chemisé de film.'),
  ('semifreddo-miel-amandes-caramelisees', 5, 'Congeler au moins 6 heures, démouler, trancher et servir avec la confiture de cerises détendue d''un peu d''eau.'),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 1, 'Préchauffer le four à 180 °C ; couper les pêches en deux, retirer le noyau et creuser un peu la chair.'),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 2, 'Écraser la chair prélevée avec la poudre d''amande, le cacao, le sucre et le jaune, jusqu''à une farce épaisse.'),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 3, 'Garnir les demi-pêches, les poser dans un plat beurré et parsemer d''amandes effilées et de noisettes de beurre.'),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 4, 'Verser le vin au fond du plat et cuire 30 à 35 minutes, jusqu''à ce que les pêches soient tendres et la farce dorée.'),
  ('pesche-ripiene-peches-farcies-amandes-cacao', 5, 'Servir tièdes, arrosées du jus de cuisson, avec le yaourt.'),
  ('torta-di-riso-bolognaise-amandes-citron', 1, 'Cuire le riz dans le lait avec le sucre, le sel et le zeste, 30 minutes à feu doux en remuant souvent, jusqu''à ce que le lait soit absorbé, puis laisser refroidir.'),
  ('torta-di-riso-bolognaise-amandes-citron', 2, 'Préchauffer le four à 170 °C, beurrer un moule ; hacher grossièrement les amandes.'),
  ('torta-di-riso-bolognaise-amandes-citron', 3, 'Ajouter au riz les œufs battus, les amandes et la vanille.'),
  ('torta-di-riso-bolognaise-amandes-citron', 4, 'Verser dans le moule et cuire 45 minutes, jusqu''à ce que le dessus soit bien doré.'),
  ('torta-di-riso-bolognaise-amandes-citron', 5, 'Laisser refroidir complètement et couper en losanges.'),
  ('castagnaccio-farine-chataigne-raisins-noix', 1, 'Préchauffer le four à 190 °C ; tremper les raisins 10 minutes dans l''eau tiède et les égoutter.'),
  ('castagnaccio-farine-chataigne-raisins-noix', 2, 'Fouetter la farine de châtaigne tamisée avec l''eau froide versée petit à petit, le sel et la moitié de l''huile, jusqu''à une pâte fluide et lisse.'),
  ('castagnaccio-farine-chataigne-raisins-noix', 3, 'Ajouter la moitié des raisins et le zeste, et verser dans un moule huilé sur une épaisseur d''un doigt.'),
  ('castagnaccio-farine-chataigne-raisins-noix', 4, 'Parsemer du reste des raisins, des noix et du reste d''huile.'),
  ('castagnaccio-farine-chataigne-raisins-noix', 5, 'Cuire 30 à 35 minutes, jusqu''à ce que le dessus soit craquelé, et servir tiède avec le yaourt au miel.')
) as v(recipe, pos, instruction)
join public.recipes r on r.slug = v.recipe;

-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.
do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      where r.slug in ('tiramisu-fraises-biscuits-cuillere-maison', 'torta-caprese-chocolat-amandes', 'cantucci-amandes-orange', 'crostata-confiture-abricot-pate-frolla', 'torta-ricotta-citron', 'zabaione-vin-blanc-fraises', 'torta-della-nonna-creme-citron-amandes', 'sbrisolona-amandes-farine-mais', 'semifreddo-miel-amandes-caramelisees', 'pesche-ripiene-peches-farcies-amandes-cacao', 'torta-di-riso-bolognaise-amandes-citron', 'castagnaccio-farine-chataigne-raisins-noix')) <> 97 then
    raise exception 'Lignes d''ingrédients manquantes dans le cinquante-septième lot de recettes.';
  end if;
end;
$$;

-- Temps d'attente (pousse, repos au frais), compté dans la durée totale.
update public.recipes r set rest_minutes = v.rest
from (values
  ('tiramisu-fraises-biscuits-cuillere-maison', 360),
  ('crostata-confiture-abricot-pate-frolla', 30),
  ('torta-ricotta-citron', 120),
  ('torta-della-nonna-creme-citron-amandes', 60),
  ('semifreddo-miel-amandes-caramelisees', 360),
  ('torta-di-riso-bolognaise-amandes-citron', 60)
) as v(slug, rest)
where r.slug = v.slug;
