# Cinquantième lot de recettes originales — exécuté par scripts/generate-recipes-lot50.py.
# Mexique et Tex-Mex (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
# région de 20 à 50 recettes (chilis, fajitas, enchiladas au poulet, quesadillas, tacos au
# poulet et au poisson, huevos rancheros, molletes et bœuf à la mexicaine existent déjà).
# Les piments séchés (guajillo, ancho, chipotle), les tomatillos, l'origan mexicain, la masa
# nixtamalisée, l'achiote, le queso fresco et le piloncillo manquent au catalogue : la recette
# le dit et propose ce qui s'en approche (piment, paprika, farine de maïs, feta, sucre roux).
# Aucun nouvel ingrédient ; le citron vert frais n'est pas utilisé (jus de citron vert seulement).
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Tacos, tortillas et maïs -----------------------------------------------------------------

recipe("tacos-al-pastor-porc-ananas", "Tacos al pastor, porc mariné au piment et à l'ananas",
       "Les tacos des taquerias de Mexico, nés de la broche des immigrés libanais : de fines tranches de porc marinées au piment, au paprika, au cumin, à l'ail, au vinaigre et au jus d'ananas, saisies à feu vif et servies dans des tortillas avec de l'ananas grillé, de l'oignon et de la coriandre.",
       4, 25, 20, ["plat", "poele", "monde"],
       ["porc-epaule 550 g | en fines tranches", "ananas 1 piece | le quart pour la marinade", "paprika 8 g", "piment 2 g", "cumin 2 g", "ail 3 piece",
        "vinaigre 2 tbsp", "huile-tournesol 2 tbsp", "tortilla 10 piece", "oignon 1 piece", "coriandre 20 g", "jus-citron-vert 2 tbsp"],
       ["Mixer un quart de l'ananas avec le paprika, le piment, le cumin, l'ail, le vinaigre et du sel, en enrober le porc et laisser mariner au moins 2 heures.",
        "Couper le reste de l'ananas en petits dés et les griller à sec dans une poêle très chaude, 4 minutes, jusqu'à ce qu'ils caramélisent.",
        "Saisir le porc par petites quantités dans l'huile très chaude, 3 minutes de chaque côté, jusqu'à ce qu'il soit grillé sur les bords, puis l'émincer.",
        "Réchauffer les tortillas à sec, 30 secondes de chaque côté.",
        "Garnir de porc, d'ananas, d'oignon et de coriandre hachés, et arroser de jus de citron vert."],
       rest=120,
       storage="Le porc se garde 3 jours au réfrigérateur ; le porc mariné cru, 24 heures.")

recipe("carnitas-porc-confit-tacos", "Carnitas, porc confit et effiloché du Michoacán, tacos",
       "Le porc du Michoacán, cuit longuement dans sa graisse avec de l'orange et de l'ail jusqu'à se défaire, puis grillé pour devenir croustillant, servi dans des tortillas avec de l'oignon, de la coriandre, de l'avocat et une salsa de tomate pimentée.",
       4, 20, 150, ["plat", "mijote", "monde", "batch-cooking"],
       ["porc-epaule 650 g | en gros cubes", "orange 1 piece", "ail 4 piece", "cumin 2 g", "laurier 2 piece", "eau 400 ml", "tortilla 10 piece",
        "oignon 1 piece", "coriandre 20 g", "avocat 1 piece", "tomate 3 piece", "piment 1 g", "jus-citron-vert 2 tbsp"],
       ["Mettre le porc salé dans une cocotte avec l'orange coupée en quatre, l'ail écrasé, le cumin, le laurier et l'eau.",
        "Cuire 2 heures à feu doux à couvert, puis découvrir et laisser l'eau s'évaporer 20 minutes, jusqu'à ce que le porc frise dans sa graisse et se dore.",
        "Effilocher la viande à la fourchette et la faire griller encore 5 minutes, jusqu'à ce qu'elle soit croustillante par endroits.",
        "Hacher les tomates avec la moitié de l'oignon, le piment, la moitié de la coriandre, le jus de citron vert et du sel ; réchauffer les tortillas.",
        "Garnir les tortillas de porc, de salsa, d'avocat en tranches, du reste d'oignon et de coriandre."],
       storage="Le porc se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("tinga-poulet-tostadas-haricots", "Tinga de poulet, tostadas aux haricots noirs",
       "Le poulet effiloché de Puebla, mijoté dans une sauce de tomates et d'oignons fondus au paprika et au piment, servi sur des tortillas croustillantes tartinées de haricots noirs écrasés, avec de la salade, de la feta et de la crème. Le paprika remplace le piment chipotle fumé.",
       4, 25, 35, ["plat", "monde"],
       ["poulet-filet 450 g", "oignon 2 piece", "ail 3 piece", "tomate-concassee 400 g", "paprika 6 g", "piment 2 g", "huile-tournesol 3 tbsp",
        "haricot-noir 400 g | égouttés", "tortilla 8 piece", "salade 1 piece", "feta 60 g", "creme 60 ml", "avocat 1 piece"],
       ["Pocher le poulet 15 minutes dans l'eau salée frémissante, puis l'effilocher.",
        "Faire fondre les oignons émincés dans une partie de l'huile, 10 minutes, puis l'ail, le paprika, le piment et la tomate, et cuire 10 minutes.",
        "Ajouter le poulet et mijoter 5 minutes, jusqu'à ce qu'il soit bien enrobé ; écraser les haricots chauds avec du sel.",
        "Badigeonner les tortillas du reste d'huile et les cuire 8 minutes au four à 200 °C, jusqu'à ce qu'elles soient croustillantes.",
        "Tartiner de haricots, garnir de poulet, de salade émincée, de feta émiettée, de crème et d'avocat."],
       storage="La tinga se garde 3 jours au réfrigérateur ; les tostadas, au moment.")

recipe("birria-boeuf-consome-tacos", "Birria de bœuf, tacos trempés dans leur bouillon",
       "La spécialité de Jalisco devenue célèbre dans le monde entier : du bœuf mijoté longuement dans un bouillon rouge au piment, au paprika, au cumin, à la cannelle et au vinaigre, effiloché en tacos dorés à la poêle, qu'on trempe dans le consommé. Le paprika et le piment remplacent les piments guajillo et ancho.",
       4, 30, 180, ["plat", "mijote", "monde", "batch-cooking"],
       ["boeuf-paleron 650 g | en gros morceaux", "tomate 3 piece", "oignon 2 piece", "ail 5 piece", "paprika 12 g", "piment 2 g", "cumin 3 g",
        "cannelle 1 g", "laurier 2 piece", "vinaigre 3 tbsp", "bouillon-boeuf 1 piece", "eau 1500 ml", "tortilla 10 piece", "emmental 60 g | râpé",
        "coriandre 20 g", "jus-citron-vert 2 tbsp"],
       ["Griller à sec les tomates, un oignon et l'ail, 8 minutes, jusqu'à ce qu'ils noircissent, puis les mixer avec le paprika, le piment, le cumin, la cannelle et le vinaigre.",
        "Mettre le bœuf dans une marmite avec cette sauce, le laurier, l'eau et le bouillon, et mijoter 2 heures 30 à couvert, jusqu'à ce qu'il se défasse.",
        "Retirer le bœuf, l'effilocher, et dégraisser le bouillon en gardant la graisse rouge de la surface.",
        "Tremper les tortillas dans cette graisse, les garnir de bœuf et de fromage, les plier et les dorer à la poêle, 2 minutes de chaque côté.",
        "Servir avec un bol de bouillon chaud à l'oignon et à la coriandre hachés, et le jus de citron vert."],
       storage="Le bœuf et le bouillon se gardent 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("tlayudas-haricots-chorizo-fromage", "Tlayudas d'Oaxaca, grandes tortillas croustillantes aux haricots et au chorizo",
       "La « pizza » des marchés d'Oaxaca : une grande tortilla grillée jusqu'à être croustillante, tartinée de haricots noirs écrasés, garnie de chorizo, de fromage fondu, de chou, de tomate et d'avocat. La mozzarella remplace le quesillo et les tortillas de blé, les grandes tortillas de maïs.",
       4, 20, 20, ["plat", "four", "monde"],
       ["tortilla 4 piece | les plus grandes possible", "haricot-noir 400 g | égouttés", "chorizo 150 g", "mozzarella 2 piece", "chou-rouge 200 g",
        "tomate 2 piece", "avocat 1 piece", "oignon 1 piece", "piment 1 g", "huile-tournesol 1 tbsp", "jus-citron-vert 1 tbsp"],
       ["Préchauffer le four à 220 °C ; faire revenir l'oignon haché dans l'huile, 5 minutes, puis le chorizo en petits dés, 4 minutes.",
        "Écraser les haricots avec le piment et du sel, en ajoutant un peu d'eau si besoin, jusqu'à une purée tartinable.",
        "Tartiner les tortillas de haricots, parsemer de chorizo et de mozzarella effilochée.",
        "Cuire 8 à 10 minutes, jusqu'à ce que les bords soient croustillants et le fromage fondu.",
        "Garnir de chou émincé au citron vert, de tomate et d'avocat en dés, et servir."],
       storage="Meilleures tout juste faites.")

recipe("sopes-chorizo-haricots-salade", "Sopes au chorizo et aux haricots, crème et salade",
       "Les petites galettes épaisses de maïs aux bords pincés des marchés mexicains : une pâte de farine de maïs cuite à la poêle, garnie de haricots noirs, de chorizo, de salade, de feta et de crème. La farine de maïs remplace la masa nixtamalisée, ce qui donne une pâte un peu plus friable.",
       4, 35, 25, ["plat", "poele", "monde"],
       ["farine-mais 300 g", "eau 300 ml | chaude", "sel 4 g", "huile-tournesol 2 tbsp", "haricot-noir 400 g | égouttés", "chorizo 150 g",
        "pomme-de-terre 300 g", "salade 1 piece", "feta 100 g", "creme 100 ml", "tomate 2 piece", "piment 1 g"],
       ["Mélanger la farine de maïs, le sel et l'eau chaude, pétrir 3 minutes jusqu'à une pâte souple, et la laisser reposer 15 minutes sous un linge.",
        "Cuire les pommes de terre en dés 12 minutes à l'eau salée, puis les faire dorer avec le chorizo en dés, 6 minutes ; écraser les haricots chauds avec le piment.",
        "Façonner des galettes épaisses, les cuire à sec 2 minutes de chaque côté, puis pincer les bords pour former un petit rebord.",
        "Les dorer dans l'huile, 2 minutes de chaque côté, jusqu'à ce qu'elles soient croustillantes dessous.",
        "Garnir de haricots, de chorizo et pommes de terre, de salade émincée, de tomate, de feta émiettée et de crème."],
       rest=15,
       storage="Les sopes se gardent 1 jour ; réchauffer à la poêle avant de garnir.")

recipe("enfrijoladas-oeufs-feta", "Enfrijoladas, tortillas nappées de crème de haricots noirs, œufs",
       "Le plat de tous les jours dans le centre du Mexique : des tortillas pliées et nappées d'une crème de haricots noirs à l'oignon et au cumin, garnies d'œufs brouillés, de feta, de crème et d'oignon rouge.",
       4, 15, 20, ["plat", "monde", "economique"],
       ["haricot-noir 800 g | égouttés", "oignon 1 piece", "ail 2 piece", "cumin 1 g", "piment 1 g", "eau 300 ml", "huile-tournesol 2 tbsp",
        "tortilla 8 piece", "oeuf 6 piece", "feta 80 g", "creme 80 ml", "oignon-rouge 1 piece"],
       ["Faire revenir l'oignon haché dans l'huile, 6 minutes, puis l'ail, le cumin et le piment, 1 minute.",
        "Ajouter les haricots et l'eau, cuire 8 minutes, puis mixer en une crème lisse et nappante.",
        "Brouiller les œufs salés à feu doux, 3 minutes, jusqu'à ce qu'ils soient pris mais crémeux.",
        "Tremper chaque tortilla chaude dans la crème de haricots, la garnir d'œufs et la plier en quatre.",
        "Napper du reste de crème de haricots et servir avec la feta, la crème et l'oignon rouge émincé."],
       storage="La crème de haricots se garde 4 jours au réfrigérateur.")

recipe("chilaquiles-rojos-poulet-oeuf", "Chilaquiles rojos au poulet, œuf au plat",
       "Le plat préféré des lendemains de fête au Mexique : des triangles de tortillas grillés jusqu'à être croustillants, mijotés juste un instant dans une salsa rouge pimentée, garnis de poulet effiloché, d'un œuf au plat, de crème, de feta et d'oignon.",
       4, 20, 30, ["plat", "poele", "monde", "anti-gaspi"],
       ["tortilla 8 piece", "huile-tournesol 3 tbsp", "tomate 4 piece", "oignon 1 piece", "ail 2 piece", "piment 2 g", "paprika 4 g",
        "bouillon-volaille 1 piece", "eau 250 ml", "poulet-filet 400 g", "oeuf 4 piece", "creme 80 ml", "feta 60 g", "coriandre 15 g"],
       ["Pocher le poulet 15 minutes dans l'eau frémissante, puis l'effilocher ; garder le bouillon.",
        "Couper les tortillas en triangles, les huiler et les cuire 10 minutes au four à 200 °C, jusqu'à ce qu'elles soient croustillantes.",
        "Mixer les tomates avec la moitié de l'oignon, l'ail, le piment, le paprika, le bouillon émietté et l'eau, et cuire 10 minutes, jusqu'à ce que la salsa épaississe.",
        "Plonger les triangles dans la salsa, remuer 1 minute pour qu'ils s'imprègnent sans ramollir, et cuire les œufs au plat.",
        "Servir aussitôt, garni de poulet, d'un œuf, de crème, de feta, du reste d'oignon émincé et de coriandre."],
       storage="La salsa se garde 3 jours ; les chilaquiles, au moment.")

# --- Plats en sauce et soupes -----------------------------------------------------------------

recipe("cochinita-pibil-porc-orange-oignons", "Cochinita pibil, porc du Yucatán à l'orange et aux oignons marinés",
       "Le porc du Yucatán, traditionnellement cuit dans un four en terre : de l'épaule marinée au jus d'orange, au vinaigre, à l'ail et aux épices, cuite très longtemps à l'étouffée jusqu'à s'effilocher, servie avec des oignons rouges marinés au citron vert et des tortillas. Le paprika remplace la pâte d'achiote.",
       4, 25, 180, ["plat", "four", "monde", "batch-cooking"],
       ["porc-epaule 650 g | en gros morceaux", "jus-orange 200 ml", "vinaigre 3 tbsp", "ail 4 piece", "paprika 10 g", "cumin 2 g", "cannelle 1 g",
        "piment 1 g", "laurier 2 piece", "oignon-rouge 2 piece", "jus-citron-vert 4 tbsp", "tortilla 10 piece", "haricot-noir 400 g | égouttés"],
       ["Mixer le jus d'orange avec le vinaigre, l'ail, le paprika, le cumin, la cannelle, le piment et du sel, en enrober le porc et laisser mariner au moins 4 heures.",
        "Émincer finement les oignons rouges, les couvrir de jus de citron vert salé et les laisser rosir au moins 1 heure.",
        "Préchauffer le four à 160 °C ; mettre le porc et sa marinade avec le laurier dans une cocotte fermée hermétiquement, et cuire 3 heures, jusqu'à ce qu'il s'effiloche.",
        "Effilocher la viande dans son jus ; réchauffer les haricots et les tortillas.",
        "Servir le porc dans les tortillas avec les haricots et les oignons marinés."],
       rest=240,
       storage="Le porc se garde 4 jours au réfrigérateur et 3 mois au congélateur ; les oignons, 1 semaine.")

recipe("mole-poulet-chocolat-riz", "Mole de poulet au chocolat et aux épices, riz",
       "Une version de tous les jours du mole poblano, la grande sauce des fêtes de Puebla : du poulet mijoté dans une sauce sombre de tomate, d'oignon, de piment, de cacahuètes, de raisins secs, de cannelle, de cumin et de chocolat noir, ni sucrée ni amère. Le paprika et le piment remplacent les piments séchés.",
       4, 30, 60, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 700 g | en morceaux", "tomate 3 piece", "oignon 1 piece", "ail 3 piece", "paprika 10 g", "piment 2 g", "cacahuete 50 g",
        "raisin-sec 30 g", "cannelle 1 g", "cumin 1 g", "chocolat-noir 40 g", "pain 30 g", "bouillon-volaille 1 piece", "eau 500 ml",
        "huile-tournesol 3 tbsp", "riz 300 g"],
       ["Dorer le poulet salé dans une partie de l'huile, 8 minutes, puis le retirer.",
        "Faire revenir l'oignon, l'ail, les cacahuètes, les raisins et le pain dans le reste d'huile, 5 minutes, jusqu'à ce qu'ils soient dorés.",
        "Mixer avec les tomates, le paprika, le piment, la cannelle, le cumin, l'eau et le bouillon en une sauce très lisse.",
        "Cuire la sauce 10 minutes en remuant, ajouter le chocolat et le poulet, et mijoter 35 minutes, jusqu'à ce que la sauce soit sombre et nappante ; cuire le riz.",
        "Servir le poulet nappé de mole avec le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("pozole-rojo-porc-mais", "Pozole rojo, soupe de maïs et de porc au piment",
       "La soupe des grandes fêtes mexicaines : du porc cuit longuement dans un bouillon rouge au piment et au paprika avec de gros grains de maïs, servie avec des garnitures fraîches que chacun ajoute, chou émincé, radis, oignon, citron vert et tostadas. Le maïs doux remplace le maïs nixtamalisé.",
       4, 25, 120, ["soupe", "plat", "mijote", "monde"],
       ["porc-epaule 700 g | en cubes", "mais 400 g | égoutté", "oignon 2 piece", "ail 4 piece", "paprika 10 g", "piment 2 g", "cumin 1 g",
        "laurier 2 piece", "bouillon-volaille 1 piece", "eau 1800 ml", "chou-vert 200 g", "radis 100 g", "jus-citron-vert 3 tbsp", "tortilla 4 piece"],
       ["Cuire le porc dans l'eau avec un oignon, l'ail, le laurier et le bouillon, 1 heure 15 à frémissement, en écumant.",
        "Délayer le paprika, le piment et le cumin dans une louche de bouillon et les verser dans la marmite.",
        "Ajouter le maïs et mijoter 30 minutes, jusqu'à ce que le porc se défasse.",
        "Pendant ce temps, griller les tortillas au four, 8 minutes, et émincer le chou, les radis et l'autre oignon.",
        "Servir la soupe brûlante avec les garnitures, le jus de citron vert et les tostadas."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur, sans les garnitures.")

recipe("sopa-azteca-tortilla-poulet", "Sopa azteca, soupe de tomate aux tortillas et au poulet",
       "La soupe de tortillas de Mexico : un bouillon de tomate parfumé au piment et à l'ail, versé sur des lanières de tortillas croustillantes, du poulet effiloché, de l'avocat, du fromage et de la crème.",
       4, 20, 35, ["soupe", "plat", "monde", "anti-gaspi"],
       ["poulet-filet 400 g", "tomate 5 piece", "oignon 1 piece", "ail 3 piece", "piment 2 g", "paprika 4 g", "bouillon-volaille 1 piece",
        "eau 1200 ml", "tortilla 6 piece", "huile-tournesol 2 tbsp", "avocat 1 piece", "feta 80 g", "creme 80 ml", "coriandre 15 g"],
       ["Pocher le poulet 15 minutes dans l'eau avec le bouillon, puis l'effilocher ; garder le bouillon.",
        "Griller à sec les tomates, l'oignon et l'ail, 8 minutes, puis les mixer avec le piment, le paprika et une louche de bouillon.",
        "Verser dans le bouillon et mijoter 15 minutes ; couper les tortillas en lanières, les huiler et les cuire 10 minutes au four à 200 °C.",
        "Répartir le poulet, les lanières croustillantes, l'avocat en dés et la feta dans les bols.",
        "Verser la soupe brûlante et servir avec la crème et la coriandre."],
       storage="La soupe se garde 3 jours au réfrigérateur ; les tortillas, au moment.")

recipe("caldo-de-res-boeuf-legumes-mais", "Caldo de res, pot-au-feu mexicain au maïs et aux légumes",
       "Le bouillon de bœuf du dimanche au Mexique : du bœuf cuit longuement avec du maïs en tronçons, des pommes de terre, des carottes, des courgettes et du chou, servi avec du riz, du citron vert, de la coriandre et du piment.",
       4, 25, 140, ["soupe", "plat", "mijote", "monde", "economique"],
       ["boeuf-jarret 600 g", "mais 300 g | égoutté", "pomme-de-terre 400 g", "carotte 3 piece", "courgette 2 piece", "chou-vert 300 g", "oignon 1 piece",
        "ail 3 piece", "tomate 2 piece", "bouillon-boeuf 1 piece", "eau 2000 ml", "riz 200 g", "coriandre 20 g", "jus-citron-vert 3 tbsp", "piment 1 g"],
       ["Cuire le bœuf dans l'eau avec l'oignon, l'ail, les tomates et le bouillon, 1 heure 30 à frémissement, en écumant.",
        "Ajouter les pommes de terre et les carottes en gros morceaux, et cuire 20 minutes.",
        "Ajouter les courgettes et le chou en quartiers et le maïs, et cuire 15 minutes ; cuire le riz.",
        "Retirer le bœuf, le couper en morceaux et le remettre dans le bouillon.",
        "Servir dans des assiettes creuses avec le riz, la coriandre, le citron vert et le piment."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("pescado-veracruzana-riz", "Poisson à la veracruzana, tomates, olives et câpres, riz",
       "Le plat de poisson du port de Veracruz, où se mêlent les cuisines mexicaine et espagnole : du poisson blanc mijoté dans une sauce de tomates, d'oignon et d'ail aux olives, aux câpres, au laurier et au piment. Avec du riz.",
       4, 20, 30, ["plat", "mijote", "monde"],
       ["cabillaud 700 g | en pavés", "tomate 5 piece", "oignon 1 piece", "ail 3 piece", "olive 60 g", "capre 20 g", "laurier 2 piece", "thym 1 g",
        "piment 1 g", "huile-olive 3 tbsp", "jus-citron-vert 2 tbsp", "riz 300 g", "persil 15 g"],
       ["Arroser le poisson de jus de citron vert et de sel, et le laisser 15 minutes au frais.",
        "Faire fondre l'oignon émincé dans l'huile, 6 minutes, puis l'ail, les tomates en dés, le laurier, le thym et le piment, 10 minutes.",
        "Ajouter les olives et les câpres et cuire 3 minutes ; cuire le riz.",
        "Poser le poisson dans la sauce, couvrir et cuire 10 minutes à feu doux, jusqu'à ce qu'il soit nacré.",
        "Parsemer de persil et servir avec le riz."],
       rest=15,
       storage="Se garde 1 jour au réfrigérateur.")

recipe("camarones-diabla-crevettes-riz", "Camarones a la diabla, crevettes en sauce pimentée, riz",
       "Les crevettes « à la diable » de la côte Pacifique : saisies à l'ail puis enrobées d'une sauce rouge très relevée au piment, au paprika et à la tomate, adoucie d'un peu de beurre. Avec du riz et de l'avocat.",
       4, 15, 25, ["plat", "poele", "monde", "express"],
       ["crevette 600 g | décortiquées", "tomate 3 piece", "oignon 1 piece", "ail 4 piece", "piment 3 g", "paprika 6 g", "ketchup 20 g", "beurre 20 g",
        "huile-tournesol 2 tbsp", "jus-citron-vert 2 tbsp", "riz 300 g", "avocat 1 piece", "coriandre 15 g"],
       ["Cuire le riz selon le paquet.",
        "Mixer les tomates avec la moitié de l'oignon, la moitié de l'ail, le piment, le paprika et le ketchup.",
        "Faire revenir le reste d'oignon et d'ail hachés dans l'huile, 3 minutes, puis la sauce, et cuire 8 minutes, jusqu'à ce qu'elle épaississe.",
        "Ajouter les crevettes et le beurre, et cuire 4 minutes, jusqu'à ce qu'elles soient roses.",
        "Arroser de jus de citron vert, parsemer de coriandre et servir avec le riz et l'avocat."],
       storage="Se garde 1 jour au réfrigérateur.")

recipe("albondigas-sauce-tomate-pimentee-riz", "Albóndigas mexicaines au riz, sauce tomate pimentée",
       "Les boulettes du Mexique, cousines des espagnoles : du bœuf haché au riz, à la menthe et au cumin, mijoté dans une sauce de tomate pimentée avec des carottes et des courgettes. Le paprika remplace le chipotle. Avec du riz rouge.",
       4, 30, 40, ["plat", "mijote", "monde"],
       ["boeuf-hache 500 g", "riz 300 g | dont 60 g dans les boulettes", "oeuf 1 piece", "menthe 10 g", "cumin 2 g", "oignon 1 piece", "ail 3 piece",
        "tomate-concassee 600 g", "paprika 6 g", "piment 2 g", "carotte 2 piece", "courgette 1 piece", "bouillon-boeuf 1 piece", "eau 400 ml",
        "huile-tournesol 2 tbsp"],
       ["Mélanger le bœuf avec la part de riz cru des boulettes, l'œuf, la menthe hachée, le cumin, la moitié de l'ail et du sel, et façonner des boulettes.",
        "Faire revenir l'oignon et le reste d'ail hachés dans l'huile, 5 minutes, puis la tomate, le paprika, le piment, l'eau et le bouillon.",
        "Ajouter les carottes et la courgette en dés, porter à frémissement et y poser les boulettes.",
        "Mijoter 35 minutes à couvert, sans remuer les premières minutes, jusqu'à ce que le riz des boulettes soit cuit ; cuire le reste du riz avec une louche de sauce.",
        "Servir les boulettes et leur sauce avec le riz."],
       storage="Se gardent 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("chiles-rellenos-poivrons-fromage-riz", "Chiles rellenos, poivrons farcis au fromage en beignet, sauce tomate",
       "Le plat des jours de fête de Puebla : des poivrons grillés et pelés, farcis de fromage, enrobés d'une pâte légère aux œufs montés, frits et servis dans une sauce tomate. Les poivrons remplacent les piments poblanos, et la mozzarella et la feta, le fromage d'Oaxaca. Avec du riz.",
       4, 40, 40, ["plat", "poele", "monde"],
       ["poivron 4 piece | allongés de préférence", "mozzarella 2 piece", "feta 100 g", "oeuf 4 piece | blancs et jaunes séparés", "farine 40 g",
        "huile-tournesol 60 ml | pour la friture", "tomate 4 piece", "oignon 1 piece", "ail 2 piece", "piment 1 g", "riz 280 g"],
       ["Griller les poivrons entiers sous le gril du four, 15 minutes, en les retournant, jusqu'à ce que la peau noircisse, puis les peler et les épépiner par une fente.",
        "Les farcir de mozzarella et de feta, refermer et les rouler dans une partie de la farine ; cuire le riz.",
        "Mixer les tomates avec l'oignon, l'ail et le piment, et cuire 10 minutes, jusqu'à ce que la sauce épaississe.",
        "Monter les blancs en neige ferme, incorporer les jaunes et le reste de farine, enrober les poivrons et les frire 3 minutes de chaque côté, jusqu'à ce qu'ils soient dorés.",
        "Servir dans la sauce tomate avec le riz."],
       storage="Meilleurs tout juste faits ; la sauce se garde 3 jours.")

recipe("calabacitas-poulet-mais-courgettes", "Calabacitas au poulet, courgettes, maïs et tomate",
       "La poêlée familiale du centre du Mexique : des courgettes, du maïs, de la tomate, de l'oignon et du piment fondus ensemble avec des morceaux de poulet, finis avec de la feta et de la crème. Avec des tortillas ou du riz.",
       4, 20, 30, ["plat", "poele", "monde", "express"],
       ["poulet-filet 500 g | en morceaux", "courgette 3 piece", "mais 300 g | égoutté", "tomate 3 piece", "oignon 1 piece", "ail 2 piece", "piment 1 g",
        "cumin 1 g", "huile-tournesol 2 tbsp", "feta 80 g", "creme 80 ml", "tortilla 8 piece"],
       ["Dorer le poulet salé dans l'huile, 6 minutes, puis le retirer.",
        "Faire revenir l'oignon et l'ail hachés, 4 minutes, puis les courgettes en dés, 6 minutes.",
        "Ajouter les tomates en dés, le maïs, le piment et le cumin, et cuire 8 minutes, jusqu'à ce que les légumes soient tendres.",
        "Remettre le poulet et cuire 4 minutes ; réchauffer les tortillas.",
        "Servir parsemé de feta, avec la crème et les tortillas."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("frijoles-charros-lardons-chorizo-riz", "Frijoles charros, haricots des cavaliers au lard et au chorizo, riz",
       "Les haricots des ranchs du nord du Mexique : des haricots mijotés avec des lardons, du chorizo, des saucisses, de la tomate, de l'oignon et du piment, servis comme un plat complet avec du riz et de la coriandre.",
       4, 20, 40, ["plat", "mijote", "monde", "economique", "batch-cooking"],
       ["haricot-rouge 800 g | égouttés", "lardon 150 g", "chorizo 100 g", "saucisse 1 piece", "tomate 3 piece", "oignon 1 piece", "ail 2 piece",
        "piment 2 g", "cumin 1 g", "bouillon-boeuf 1 piece", "eau 500 ml", "coriandre 20 g", "riz 240 g"],
       ["Faire dorer les lardons, 5 minutes, puis le chorizo et les saucisses en rondelles, 5 minutes.",
        "Ajouter l'oignon et l'ail hachés, 5 minutes, puis les tomates en dés, le piment et le cumin, 5 minutes.",
        "Ajouter les haricots, l'eau et le bouillon, et mijoter 25 minutes, jusqu'à ce que le bouillon soit parfumé et un peu épais ; cuire le riz.",
        "Ajouter la moitié de la coriandre hachée.",
        "Servir en bols avec le riz et le reste de coriandre."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("torta-milanesa-poulet-avocat", "Torta de milanesa, sandwich mexicain au poulet pané",
       "Le sandwich des comptoirs de Mexico : un pain moelleux garni d'une escalope de poulet panée et dorée, de haricots noirs écrasés, d'avocat, de tomate, d'oignon, de salade et de piment.",
       4, 25, 20, ["plat", "poele", "monde"],
       ["poulet-filet 3 piece | ouverts en deux et aplatis", "farine 40 g", "oeuf 2 piece", "chapelure 80 g", "huile-tournesol 40 ml", "pain 320 g | 4 pains moelleux",
        "haricot-noir 300 g | égouttés", "avocat 1 piece", "tomate 2 piece", "oignon-rouge 1 piece", "salade 1 piece", "piment 1 g"],
       ["Saler les escalopes, les passer dans la farine, l'œuf battu puis la chapelure.",
        "Les dorer dans l'huile, 4 minutes de chaque côté, jusqu'à ce qu'elles soient dorées et cuites à cœur, puis les égoutter.",
        "Écraser les haricots chauds avec le piment et du sel.",
        "Ouvrir les pains et les griller légèrement, puis tartiner de haricots d'un côté et d'avocat écrasé de l'autre.",
        "Garnir d'une escalope, de tomate, d'oignon rouge et de salade, et servir."],
       storage="Meilleure tout juste faite.")

# --- Tex-Mex ----------------------------------------------------------------------------------

recipe("burritos-boeuf-riz-haricots", "Burritos au bœuf, riz et haricots",
       "Le burrito des comptoirs de Californie et du Texas : une grande tortilla roulée autour de bœuf épicé au cumin et au paprika, de riz à la tomate, de haricots, de cheddar, de salade et de crème, dorée à la poêle pour la fermer.",
       4, 25, 30, ["plat", "poele", "monde", "lunch-box"],
       ["boeuf-hache 400 g", "oignon 1 piece", "ail 2 piece", "cumin 3 g", "paprika 5 g", "piment 1 g", "concentre-tomate 30 g", "riz 160 g",
        "haricot-noir 300 g | égouttés", "cheddar 60 g | râpé", "tortilla 8 piece | les plus grandes possible", "salade 1 piece", "creme 60 ml",
        "huile-tournesol 1 tbsp"],
       ["Cuire le riz avec la moitié du concentré, du sel et la quantité d'eau indiquée sur le paquet.",
        "Faire revenir l'oignon et l'ail hachés dans l'huile, 4 minutes, puis le bœuf, 6 minutes, le cumin, le paprika, le piment, le reste de concentré et un peu d'eau, 5 minutes.",
        "Réchauffer les haricots et les tortillas.",
        "Garnir chaque tortilla de riz, de haricots, de bœuf, de cheddar, de salade émincée et de crème, replier les côtés et rouler serré.",
        "Dorer les burritos à la poêle sèche, soudure dessous, 2 minutes de chaque côté."],
       storage="Se gardent 2 jours au réfrigérateur et 2 mois au congélateur, sans la salade ni la crème.")

recipe("nachos-gratines-boeuf-haricots", "Nachos gratinés au bœuf, haricots et cheddar",
       "Le plat à partager des stades texans servi en plat complet : des triangles de tortillas cuits au four jusqu'à être croustillants, couverts de bœuf épicé, de haricots noirs et de cheddar fondu, garnis de tomate, d'avocat, d'oignon et de crème.",
       4, 20, 25, ["plat", "four", "monde"],
       ["tortilla 6 piece", "huile-tournesol 2 tbsp", "boeuf-hache 350 g", "oignon 1 piece", "cumin 2 g", "paprika 4 g", "piment 1 g",
        "haricot-noir 400 g | égouttés", "cheddar 80 g | râpé", "tomate 2 piece", "avocat 1 piece", "creme 80 ml", "jus-citron-vert 1 tbsp"],
       ["Préchauffer le four à 200 °C ; couper les tortillas en triangles, les huiler légèrement et les cuire 10 minutes, jusqu'à ce qu'ils soient croustillants.",
        "Faire revenir la moitié de l'oignon haché, 4 minutes, puis le bœuf, 6 minutes, avec le cumin, le paprika et le piment.",
        "Répartir les triangles dans un plat, couvrir de bœuf, de haricots et de cheddar.",
        "Gratiner 8 minutes, jusqu'à ce que le fromage soit fondu et bouillonnant.",
        "Garnir de tomate, d'avocat et du reste d'oignon en dés au citron vert, et de crème."],
       storage="Meilleurs tout juste faits ; la garniture se garde 3 jours.")

recipe("taco-salad-boeuf-haricots-cheddar", "Taco salad texane au bœuf, haricots et cheddar",
       "La grande salade des diners du Texas : de la salade croquante, du bœuf épicé encore tiède, des haricots, du maïs, de la tomate, du cheddar et de l'avocat, des lanières de tortillas croustillantes et une sauce crémeuse au citron vert.",
       4, 25, 20, ["plat", "salade", "monde"],
       ["boeuf-hache 400 g", "cumin 2 g", "paprika 4 g", "piment 1 g", "salade 2 piece", "haricot-rouge 400 g | égouttés", "mais 200 g | égoutté",
        "tomate 3 piece", "cheddar 100 g | râpé", "avocat 1 piece", "tortilla 4 piece", "huile-tournesol 1 tbsp", "yaourt 2 piece",
        "jus-citron-vert 2 tbsp"],
       ["Couper les tortillas en lanières, les huiler et les cuire 8 minutes au four à 200 °C, jusqu'à ce qu'elles soient croustillantes.",
        "Saisir le bœuf avec le cumin, le paprika, le piment et du sel, 7 minutes, jusqu'à ce qu'il soit bien doré.",
        "Mélanger les yaourts avec le jus de citron vert et du sel.",
        "Répartir la salade émincée, les haricots, le maïs, les tomates en dés et l'avocat dans des assiettes creuses.",
        "Ajouter le bœuf tiède, le cheddar, les lanières croustillantes et la sauce."],
       storage="Les éléments se gardent 2 jours à part ; assembler au moment.")

recipe("king-ranch-chicken-gratin-tortillas", "King Ranch chicken, gratin texan de poulet et tortillas",
       "Le gratin des repas de famille au Texas, nommé d'après le plus grand ranch de l'État : des couches de tortillas, de poulet effiloché, de poivrons, d'oignon et de tomate pimentée, liées à une sauce crémeuse et couvertes de cheddar fondu.",
       6, 30, 40, ["plat", "four", "monde", "batch-cooking"],
       ["poulet-filet 700 g", "tortilla 10 piece", "oignon 1 piece", "poivron 2 piece", "ail 2 piece", "tomate-concassee 400 g", "piment 2 g",
        "cumin 2 g", "beurre 30 g", "farine 30 g", "lait 400 ml", "creme 150 ml", "cheddar 150 g | râpé", "bouillon-volaille 1 piece"],
       ["Pocher le poulet 15 minutes dans l'eau avec le bouillon, puis l'effilocher ; garder une louche de bouillon.",
        "Faire revenir l'oignon, les poivrons et l'ail hachés dans le beurre, 6 minutes, puis ajouter la farine, et verser le lait et le bouillon en fouettant.",
        "Cuire 4 minutes, jusqu'à ce que la sauce épaississe, puis ajouter la crème, la tomate, le piment, le cumin et le poulet ; préchauffer le four à 190 °C.",
        "Dans un plat, alterner tortillas coupées en quartiers, préparation au poulet et cheddar, en finissant par le fromage.",
        "Cuire 25 minutes, jusqu'à ce que le dessus soit doré et bouillonnant, et laisser reposer 5 minutes."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

# --- Petits-déjeuners et desserts -------------------------------------------------------------

recipe("breakfast-tacos-oeufs-chorizo-pommes-de-terre", "Breakfast tacos texans, œufs, chorizo et pommes de terre",
       "Le petit-déjeuner d'Austin et de San Antonio : des tortillas chaudes garnies d'œufs brouillés, de chorizo et de pommes de terre dorées, de cheddar et d'une salsa de tomate pimentée.",
       4, 15, 20, ["petit-dejeuner", "sale", "poele", "monde"],
       ["oeuf 8 piece", "chorizo 100 g", "pomme-de-terre 300 g", "oignon 1 piece", "cheddar 60 g | râpé", "tortilla 8 piece", "tomate 2 piece",
        "piment 1 g", "coriandre 10 g", "huile-tournesol 1 tbsp"],
       ["Cuire les pommes de terre en petits dés dans l'huile, 12 minutes, avec la moitié de l'oignon haché, jusqu'à ce qu'elles soient dorées.",
        "Ajouter le chorizo en dés et cuire 3 minutes.",
        "Verser les œufs battus salés et remuer doucement 3 minutes, jusqu'à ce qu'ils soient pris mais crémeux.",
        "Hacher les tomates avec le reste d'oignon, le piment, la coriandre et du sel ; réchauffer les tortillas.",
        "Garnir les tortillas d'œufs, de cheddar et de salsa."],
       storage="Meilleurs tout juste faits.")

recipe("champurrado-chocolat-mais-cannelle", "Champurrado, chocolat chaud épais au maïs et à la cannelle",
       "La boisson des matins froids et des fêtes des morts au Mexique : un atole, une bouillie de maïs délayée dans du lait, épaissie et parfumée au chocolat, à la cannelle et au sucre roux, qu'on boit brûlant avec des churros ou du pain sucré. Le sucre roux remplace le piloncillo.",
       4, 5, 15, ["boisson", "petit-dejeuner", "monde"],
       ["farine-mais 50 g", "lait 800 ml", "eau 200 ml", "chocolat-noir 80 g", "sucre-roux 50 g", "cannelle 2 g | ou un bâton", "extrait-vanille 1 tsp"],
       ["Délayer la farine de maïs dans l'eau froide, jusqu'à ce qu'il n'y ait plus de grumeaux.",
        "Chauffer le lait avec la cannelle, le sucre roux et la vanille, jusqu'à frémissement.",
        "Ajouter le chocolat haché et fouetter 2 minutes, jusqu'à ce qu'il soit fondu.",
        "Verser la farine délayée en fouettant et cuire 8 minutes à feu doux, sans cesser de fouetter, jusqu'à ce que la boisson épaississe et nappe la cuillère.",
        "Servir brûlant."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer en fouettant avec un peu de lait.")

recipe("pastel-elote-gateau-mais", "Pastel de elote, gâteau moelleux au maïs",
       "Le gâteau des goûters mexicains : du maïs mixé avec du lait concentré sucré, des œufs, du beurre et un peu de farine, cuit jusqu'à être doré dessus, entre le flan et le gâteau, au goût doux de maïs et de vanille.",
       8, 15, 50, ["dessert", "four", "monde"],
       ["mais 600 g | égoutté", "lait-concentre-sucre 300 g", "oeuf 4 piece", "beurre 100 g | fondu", "farine 80 g", "levure-chimique 8 g",
        "extrait-vanille 1 tsp", "cannelle 1 g"],
       ["Préchauffer le four à 180 °C et beurrer un moule.",
        "Mixer le maïs avec le lait concentré, les œufs, le beurre fondu et la vanille, jusqu'à une pâte presque lisse.",
        "Ajouter la farine, la levure et la cannelle et mélanger juste ce qu'il faut.",
        "Verser dans le moule et cuire 45 à 50 minutes, jusqu'à ce que le dessus soit doré et qu'une lame ressorte presque sèche.",
        "Laisser refroidir avant de démouler et de couper."],
       storage="Se garde 4 jours au réfrigérateur.")

recipe("capirotada-pain-sirop-cannelle-raisins", "Capirotada, pudding de pain au sirop de cannelle",
       "Le dessert du Carême au Mexique, pour ne rien perdre du pain : des tranches de pain dorées au beurre, imbibées d'un sirop de sucre roux à la cannelle, en couches avec des raisins secs, des cacahuètes et du fromage, cuites au four. Le sucre roux remplace le piloncillo.",
       6, 20, 30, ["dessert", "four", "monde", "anti-gaspi"],
       ["pain 300 g | rassis, en tranches", "beurre 60 g", "sucre-roux 150 g", "eau 400 ml", "cannelle 3 g | ou un bâton", "raisin-sec 60 g",
        "cacahuete 50 g", "feta 60 g", "extrait-vanille 1 tsp"],
       ["Porter l'eau à ébullition avec le sucre roux, la cannelle et la vanille, et cuire 10 minutes, jusqu'à un sirop léger.",
        "Dorer les tranches de pain dans le beurre, 2 minutes de chaque côté ; préchauffer le four à 180 °C.",
        "Disposer une couche de pain dans un plat, parsemer de raisins, de cacahuètes concassées et de feta émiettée, et recommencer.",
        "Arroser lentement de sirop chaud, jusqu'à ce que le pain soit bien imbibé.",
        "Cuire 20 minutes, jusqu'à ce que le dessus soit doré, et servir tiède."],
       storage="Se garde 3 jours au réfrigérateur ; réchauffer au four.")

recipe("bunuelos-cannelle-sucre", "Buñuelos, galettes frites à la cannelle et au sucre",
       "Les beignets des posadas de Noël au Mexique : une pâte fine étalée en grandes galettes, frite jusqu'à être croustillante et dorée comme de la dentelle, puis couverte de sucre à la cannelle.",
       6, 30, 20, ["dessert", "poele", "monde"],
       ["farine 300 g", "levure-chimique 5 g", "sucre 110 g | dont 80 g pour enrober", "oeuf 1 piece", "beurre 30 g | fondu", "eau 120 ml | tiède",
        "sel 1 g", "cannelle 4 g", "huile-tournesol 120 ml | pour la friture"],
       ["Mélanger la farine, la levure, une partie du sucre et le sel, puis l'œuf, le beurre et l'eau, et pétrir 5 minutes jusqu'à une pâte lisse.",
        "Laisser reposer 30 minutes sous un linge.",
        "Diviser en boules, les étaler en galettes très fines.",
        "Les frire une à une dans l'huile chaude, 1 minute de chaque côté, jusqu'à ce qu'elles soient dorées et croustillantes, puis les égoutter.",
        "Saupoudrer aussitôt du reste de sucre mélangé à la cannelle."],
       rest=30,
       storage="Se gardent 3 jours dans une boîte hermétique.")

recipe("paletas-mangue-citron-vert-piment", "Paletas de mangue au citron vert et au piment",
       "Les glaces à l'eau des paleterías mexicaines : de la mangue mixée avec du jus de citron vert et un peu de sucre, prise en bâtonnets au congélateur, et relevée d'une pincée de piment et de sel comme on aime là-bas.",
       6, 15, 0, ["dessert", "sans-cuisson", "monde"],
       ["mangue 3 piece | bien mûres", "jus-citron-vert 4 tbsp", "sucre 50 g", "eau 150 ml", "piment 1 g", "sel 1 g"],
       ["Faire fondre le sucre dans l'eau tiède en remuant.",
        "Mixer la chair des mangues avec le sirop et le jus de citron vert, jusqu'à une purée lisse.",
        "Verser dans des moules à glace, planter les bâtonnets et congeler au moins 6 heures.",
        "Mélanger le piment et le sel.",
        "Démouler en passant les moules sous l'eau tiède et saupoudrer de piment salé au moment de servir."],
       rest=360,
       storage="Se gardent 2 mois au congélateur.")
