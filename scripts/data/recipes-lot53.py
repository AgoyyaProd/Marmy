# Cinquante-troisième lot de recettes originales — exécuté par scripts/generate-recipes-lot53.py.
# Inde (tag « monde ») : 17 plats, 1 petit-déjeuner et 2 desserts, pour porter la région de 30 à
# 50 recettes (butter chicken, biryani, poulet tikka, aloo gobi, dahls, curry de pois chiches,
# chapatis, naans, lassi et quelques autres existent déjà).
# Le paneer, le garam masala, la cardamome, les clous de girofle, les graines de moutarde, le
# tamarin, les noix de cajou, le safran, le ghee et les lentilles noires manquent au catalogue :
# le curry, la cannelle et le cumin composent le mélange d'épices, le beurre remplace le ghee, le
# jus de citron le tamarin, la poudre d'amande les noix de cajou, et chaque recette le dit.
# Aucun nouvel ingrédient. Le paratha et le roll utilisent la farine complète (atta).
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Plats ------------------------------------------------------------------------------------

recipe("rajma-chawal-haricots-rouges-riz", "Rajma chawal, haricots rouges à la tomate et aux épices, riz",
       "Le repas du dimanche des familles du Pendjab : des haricots rouges mijotés dans une sauce épaisse d'oignon, de tomate, d'ail, de gingembre et d'épices, servis sur du riz basmati avec une raïta au concombre.",
       4, 20, 40, ["plat", "mijote", "monde", "economique"],
       ["haricot-rouge 800 g | égouttés", "oignon 2 piece", "ail 4 piece", "gingembre 20 g", "tomate-concassee 400 g", "cumin 3 g",
        "curry 6 g", "cannelle 1 g", "piment 1 g", "beurre 30 g", "riz-basmati 280 g", "yaourt 4 piece", "concombre 1 piece", "coriandre 15 g"],
       ["Faire dorer les oignons hachés dans le beurre, 10 minutes, jusqu'à ce qu'ils soient bien bruns.",
        "Ajouter l'ail, le gingembre et les épices, 1 minute, puis la tomate, et cuire 10 minutes, jusqu'à ce que l'huile perle en surface.",
        "Ajouter les haricots et un verre d'eau, écraser une partie des haricots à la cuillère et mijoter 20 minutes, jusqu'à ce que la sauce soit épaisse ; cuire le riz.",
        "Mélanger les yaourts avec le concombre râpé et pressé et du sel.",
        "Parsemer de coriandre et servir avec le riz et la raïta."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("rogan-josh-agneau-yaourt-paprika", "Rogan josh, agneau mijoté au yaourt et au paprika à la cachemirienne",
       "Le curry rouge du Cachemire, coloré par le piment doux plutôt que par la tomate : de l'épaule d'agneau saisie puis mijotée longuement avec du yaourt, du paprika, du gingembre, de la cannelle et du cumin, jusqu'à ce que la sauce soit sombre et brillante. Avec du riz.",
       4, 25, 100, ["plat", "mijote", "monde"],
       ["agneau 800 g | épaule, en cubes", "yaourt 2 piece", "oignon 2 piece", "ail 4 piece", "gingembre 20 g", "paprika 8 g", "cumin 2 g",
        "cannelle 2 g", "curry 4 g", "laurier 2 piece", "huile-tournesol 3 tbsp", "eau 300 ml", "riz-basmati 280 g"],
       ["Dorer l'agneau dans l'huile en deux fois, 10 minutes, puis le réserver.",
        "Faire dorer les oignons hachés, 8 minutes, puis l'ail, le gingembre, le laurier et les épices, 1 minute.",
        "Remettre l'agneau, ajouter le yaourt battu cuillerée par cuillerée en remuant pour qu'il ne tranche pas, puis l'eau.",
        "Couvrir et mijoter 1 heure 20 à feu doux, jusqu'à ce que la viande soit fondante et la sauce réduite ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("keema-aloo-boeuf-hache-pommes-de-terre", "Keema aloo, bœuf haché épicé aux pommes de terre et aux petits pois",
       "Le hachis épicé des cantines de Mumbai, qu'on mange à la cuillère avec du pain : du bœuf haché revenu avec l'oignon, la tomate, le gingembre et les épices, mijoté avec des dés de pommes de terre et des petits pois. Avec des chapatis ou du riz.",
       4, 20, 35, ["plat", "mijote", "monde", "economique"],
       ["boeuf-hache 500 g", "pomme-de-terre 400 g", "petits-pois-carottes 200 g", "oignon 2 piece", "ail 3 piece", "gingembre 15 g",
        "tomate-concassee 300 g", "cumin 3 g", "curry 6 g", "curcuma 2 g", "huile-tournesol 2 tbsp", "coriandre 15 g", "riz-basmati 240 g"],
       ["Faire dorer les oignons hachés dans l'huile, 8 minutes, puis l'ail, le gingembre et les épices, 1 minute.",
        "Ajouter le bœuf et le faire revenir 6 minutes en l'émiettant, jusqu'à ce qu'il soit bien doré.",
        "Ajouter la tomate, les pommes de terre en petits dés et un verre d'eau, couvrir et mijoter 15 minutes.",
        "Ajouter les petits pois et cuire 5 minutes, jusqu'à ce que les pommes de terre soient tendres ; cuire le riz.",
        "Parsemer de coriandre et servir avec le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("korma-poulet-amande-yaourt", "Korma de poulet à l'amande et au yaourt",
       "Le curry doux et crémeux des cuisines mogholes : du poulet mijoté dans une sauce d'oignon fondu, de yaourt et d'amandes en poudre, parfumée de cannelle et de gingembre, sans piquant. La poudre d'amande remplace les noix de cajou. Avec du riz basmati.",
       4, 20, 40, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 700 g | désossés", "yaourt 2 piece", "poudre-amande 50 g", "oignon 2 piece", "ail 3 piece", "gingembre 15 g",
        "cannelle 2 g", "curry 4 g", "curcuma 1 g", "beurre 30 g", "creme 100 ml", "eau 200 ml", "riz-basmati 280 g"],
       ["Faire fondre doucement les oignons émincés dans le beurre, 12 minutes, sans les colorer.",
        "Ajouter l'ail, le gingembre et les épices, 1 minute, puis le poulet en morceaux, et le faire revenir 5 minutes.",
        "Ajouter le yaourt, la poudre d'amande et l'eau, couvrir et mijoter 20 minutes.",
        "Ajouter la crème et cuire 5 minutes à découvert, jusqu'à une sauce nappante ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("macher-jhol-cabillaud-pommes-de-terre", "Macher jhol, curry bengali de poisson aux pommes de terre",
       "Le curry léger de tous les jours au Bengale, plus bouillon que sauce : des morceaux de poisson blanc dorés au curcuma, puis mijotés avec des pommes de terre, de la tomate, du cumin et du gingembre. Avec du riz.",
       4, 20, 30, ["plat", "mijote", "monde"],
       ["cabillaud 600 g", "pomme-de-terre 500 g", "tomate 2 piece", "oignon 1 piece", "gingembre 15 g", "cumin 3 g", "curcuma 3 g",
        "piment 1 g", "huile-tournesol 3 tbsp", "eau 500 ml", "coriandre 15 g", "riz-basmati 280 g"],
       ["Couper le poisson en gros morceaux, les frotter de la moitié du curcuma et de sel, et les dorer dans l'huile, 2 minutes de chaque côté ; les réserver.",
        "Dans la même huile, faire revenir les pommes de terre en bâtonnets, 5 minutes, puis l'oignon émincé, le gingembre, le cumin, le piment et le reste de curcuma, 2 minutes.",
        "Ajouter les tomates en dés et l'eau, et mijoter 15 minutes, jusqu'à ce que les pommes de terre soient tendres ; cuire le riz.",
        "Remettre le poisson et cuire 5 minutes à frémissement, jusqu'à ce qu'il se détache en lamelles.",
        "Parsemer de coriandre et servir avec le riz."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("vindaloo-porc-vinaigre-piment", "Vindaloo de porc au vinaigre, à l'ail et au piment",
       "Le curry de Goa né de la rencontre entre la cuisine portugaise et les épices indiennes : du porc mariné dans le vinaigre, l'ail, le gingembre, le paprika et le piment, puis mijoté jusqu'à une sauce acidulée, rouge et piquante. Avec du riz.",
       4, 25, 90, ["plat", "mijote", "monde", "batch-cooking"],
       ["porc-epaule 800 g | en cubes", "vinaigre 5 tbsp", "ail 6 piece", "gingembre 20 g", "paprika 8 g", "piment 3 g", "cumin 3 g",
        "cannelle 2 g", "curcuma 2 g", "oignon 2 piece", "tomate-concassee 200 g", "sucre 10 g", "huile-tournesol 3 tbsp", "riz-basmati 280 g"],
       ["Mixer l'ail, le gingembre, les épices et le vinaigre en pâte, en enrober le porc et laisser mariner au moins 2 heures au frais.",
        "Faire dorer les oignons émincés dans l'huile, 10 minutes.",
        "Ajouter le porc et sa marinade et faire revenir 8 minutes, jusqu'à ce que la viande colore.",
        "Ajouter la tomate, le sucre et un verre d'eau, couvrir et mijoter 1 heure 10, jusqu'à ce que le porc soit fondant et la sauce épaisse ; cuire le riz.",
        "Servir avec le riz."],
       rest=120,
       storage="Se garde 5 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("saag-murgh-poulet-epinards-epices", "Saag murgh, poulet aux épinards fondus et aux épices",
       "Le curry vert du Pendjab : du poulet mijoté dans une purée d'épinards relevée d'ail, de gingembre, de cumin et de piment, adoucie d'un peu de crème. Avec des chapatis ou du riz.",
       4, 20, 35, ["plat", "mijote", "monde"],
       ["poulet-filet 650 g", "epinard 600 g", "oignon 2 piece", "ail 4 piece", "gingembre 20 g", "tomate 2 piece", "cumin 3 g", "curry 5 g",
        "piment 1 g", "beurre 30 g", "creme 80 ml", "riz-basmati 280 g"],
       ["Blanchir les épinards 2 minutes, les égoutter et les mixer en purée grossière.",
        "Faire dorer les oignons hachés dans le beurre, 8 minutes, puis l'ail, le gingembre, le cumin, le curry et le piment, 1 minute.",
        "Ajouter les tomates en dés, 5 minutes, puis le poulet en morceaux, et le faire revenir 5 minutes.",
        "Ajouter la purée d'épinards et mijoter 12 minutes, puis la crème, 2 minutes, jusqu'à ce que le poulet soit cuit à cœur ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("poulet-chettinad-coco-poivre", "Poulet chettinad, curry du Tamil Nadu à la noix de coco grillée et au poivre",
       "Le curry le plus parfumé du sud de l'Inde : du poulet mijoté dans une pâte de noix de coco râpée grillée à sec avec du poivre noir, du cumin, de la cannelle et du piment, liée à l'oignon et à la tomate. Avec du riz.",
       4, 25, 40, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 750 g | désossés", "noix-coco-rapee 50 g", "poivre 4 g", "cumin 3 g", "cannelle 2 g", "curry 4 g", "curcuma 2 g",
        "piment 2 g", "oignon 2 piece", "tomate 2 piece", "ail 4 piece", "gingembre 15 g", "huile-tournesol 3 tbsp", "riz-basmati 280 g"],
       ["Griller à sec la noix de coco avec le poivre, le cumin, la cannelle et le piment, 4 minutes, jusqu'à ce qu'elle soit blonde, puis mixer avec un peu d'eau en pâte.",
        "Faire dorer les oignons émincés dans l'huile, 8 minutes, puis l'ail, le gingembre, le curry et le curcuma, 1 minute.",
        "Ajouter les tomates en dés et cuire 5 minutes, puis le poulet en morceaux, 5 minutes.",
        "Ajouter la pâte de coco et un verre d'eau, couvrir et mijoter 20 minutes, jusqu'à ce que le poulet soit tendre et la sauce épaisse ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("beef-ularthiyathu-boeuf-coco-poivre-kerala", "Beef ularthiyathu, bœuf sauté sec du Kerala à la coco et au poivre",
       "Le plat de fête des chrétiens du Kerala : du bœuf cuit d'abord avec les épices jusqu'à être tendre, puis longuement sauté avec de l'oignon, de l'ail, du gingembre, de fines lamelles de noix de coco et beaucoup de poivre, jusqu'à ce qu'il soit sombre et presque sec. Avec du riz et une salade de concombre.",
       4, 25, 100, ["plat", "poele", "monde"],
       ["boeuf-paleron 700 g | en petits cubes", "noix-coco-rapee 40 g", "oignon 2 piece", "ail 5 piece", "gingembre 20 g", "poivre 4 g",
        "curry 6 g", "curcuma 2 g", "piment 2 g", "vinaigre 1 tbsp", "huile-tournesol 3 tbsp", "eau 400 ml", "riz-basmati 280 g", "concombre 1 piece"],
       ["Cuire le bœuf avec la moitié de l'ail et du gingembre, le curcuma, le piment, la moitié du curry, le vinaigre, l'eau et du sel, 1 heure à couvert, jusqu'à ce qu'il soit tendre.",
        "Faire dorer la noix de coco dans l'huile, 3 minutes, puis les oignons émincés et le reste d'ail et de gingembre, 10 minutes.",
        "Ajouter le bœuf égoutté, le reste de curry et le poivre, et faire sauter 20 minutes à feu moyen en remuant, jusqu'à ce qu'il soit sombre et presque sec ; ajouter un peu de jus de cuisson s'il attache.",
        "Cuire le riz ; couper le concombre en dés et le saler.",
        "Servir le bœuf avec le riz et le concombre."],
       storage="Se garde 4 jours au réfrigérateur ; se réchauffe à la poêle.")

recipe("khichdi-riz-lentilles-legumes-raita", "Khichdi, riz et lentilles mijotés aux légumes, raïta",
       "Le plat qui console toute l'Inde, celui des malades, des enfants et des soirs de fatigue : du riz et des lentilles cuits ensemble jusqu'à devenir fondants, avec des légumes, du curcuma et du cumin, arrosés au dernier moment de beurre épicé. Avec une raïta.",
       4, 15, 35, ["plat", "mijote", "monde", "economique"],
       ["riz-basmati 200 g", "lentille-corail 200 g", "carotte 2 piece", "petits-pois-carottes 150 g", "tomate 1 piece", "gingembre 15 g",
        "curcuma 3 g", "cumin 3 g", "piment 1 g", "beurre 40 g", "eau 1300 ml", "yaourt 4 piece", "coriandre 15 g"],
       ["Rincer le riz et les lentilles ensemble, jusqu'à ce que l'eau soit claire.",
        "Les cuire avec l'eau, le curcuma, le gingembre râpé, les carottes en dés, la tomate et du sel, 25 minutes à couvert, en remuant de temps en temps, jusqu'à une texture de porridge épais.",
        "Ajouter les petits pois et cuire 5 minutes.",
        "Faire mousser le beurre avec le cumin et le piment, 1 minute, et le verser sur le khichdi.",
        "Servir avec les yaourts salés et la coriandre."],
       storage="Se garde 3 jours au réfrigérateur ; détendre d'un peu d'eau en réchauffant.")

recipe("jalfrezi-poulet-poivrons-oignons", "Jalfrezi de poulet aux poivrons et aux oignons sautés",
       "Le curry sauté des cuisines anglo-indiennes : du poulet mariné aux épices, saisi à feu vif avec de gros morceaux de poivrons et d'oignons encore croquants, dans une sauce tomate courte et relevée. Avec du riz.",
       4, 20, 25, ["plat", "poele", "monde"],
       ["poulet-filet 650 g", "poivron 3 piece", "oignon 2 piece", "tomate 3 piece", "ail 3 piece", "gingembre 15 g", "cumin 3 g",
        "curry 6 g", "curcuma 2 g", "piment 2 g", "yaourt 1 piece", "huile-tournesol 3 tbsp", "coriandre 15 g", "riz-basmati 280 g"],
       ["Mariner le poulet en morceaux avec le yaourt, le curcuma, la moitié du curry et du sel, 20 minutes.",
        "Saisir le poulet dans une partie de l'huile très chaude, 6 minutes, jusqu'à ce qu'il soit doré, et le réserver.",
        "Faire sauter les poivrons et les oignons en gros morceaux dans le reste d'huile, 5 minutes, jusqu'à ce qu'ils soient grillés mais croquants.",
        "Ajouter l'ail, le gingembre, le cumin, le piment et le reste de curry, 1 minute, puis les tomates en dés et le poulet, et cuire 8 minutes ; cuire le riz.",
        "Parsemer de coriandre et servir avec le riz."],
       rest=20,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("kathi-roll-poulet-chapati-oignon", "Kathi roll, poulet épicé roulé dans un paratha à l'œuf",
       "Le roulé des rues de Calcutta : un pain plat à la farine complète doré à la poêle avec un œuf battu collé dessus, garni de poulet mariné aux épices et grillé, d'oignon rouge au citron et d'une sauce au yaourt et à la menthe.",
       4, 40, 30, ["plat", "poele", "monde", "lunch-box"],
       ["farine-complete 250 g", "eau 160 ml | tiède", "huile-tournesol 3 tbsp", "sel 3 g", "poulet-filet 550 g", "yaourt 2 piece | dont 1 pour la sauce",
        "curry 6 g", "paprika 3 g", "gingembre 10 g", "ail 2 piece", "oeuf 4 piece", "oignon-rouge 2 piece", "jus-citron 2 tbsp", "menthe 10 g"],
       ["Pétrir la farine, le sel, une cuillerée d'huile et l'eau 5 minutes, jusqu'à une pâte souple, et la laisser reposer 20 minutes ; mariner le poulet en lanières avec un yaourt, le curry, le paprika, l'ail et le gingembre.",
        "Griller le poulet dans une poêle très chaude avec un peu d'huile, 8 minutes, jusqu'à ce qu'il soit doré et cuit à cœur.",
        "Émincer les oignons rouges et les mélanger au jus de citron et au sel ; mélanger l'autre yaourt avec la menthe hachée.",
        "Étaler la pâte en quatre disques fins et les cuire à la poêle, 1 minute de chaque côté ; verser un œuf battu dans la poêle, poser le pain dessus et cuire 1 minute, jusqu'à ce que l'œuf colle au pain.",
        "Garnir chaque pain côté œuf de poulet, d'oignon et de sauce, et le rouler serré."],
       rest=20,
       storage="Le poulet mariné se garde 1 jour au réfrigérateur ; les rolls se mangent tout de suite.")

recipe("dal-makhani-lentilles-haricots-beurre", "Dal makhani, lentilles et haricots rouges au beurre et à la crème",
       "Le dal crémeux des restaurants de Delhi, qu'on laisse mijoter des heures : des lentilles et des haricots rouges fondus dans une sauce de tomate, de beurre, de gingembre et d'ail, finie à la crème. Les lentilles vertes remplacent les lentilles noires. Avec du riz et des chapatis.",
       4, 15, 70, ["plat", "mijote", "monde", "batch-cooking"],
       ["lentille-verte 250 g", "haricot-rouge 400 g | égouttés", "beurre 50 g", "oignon 1 piece", "ail 4 piece", "gingembre 20 g",
        "tomate-concassee 400 g", "cumin 3 g", "curry 5 g", "piment 1 g", "creme 100 ml", "eau 1000 ml", "riz-basmati 240 g"],
       ["Cuire les lentilles dans l'eau salée, 30 minutes, jusqu'à ce qu'elles soient très tendres.",
        "Faire fondre l'oignon haché dans la moitié du beurre, 8 minutes, puis l'ail, le gingembre et les épices, 1 minute, et la tomate, 10 minutes.",
        "Ajouter les lentilles avec leur eau et les haricots, écraser une partie à la cuillère et mijoter 30 minutes à feu doux, en remuant souvent, jusqu'à une texture crémeuse ; cuire le riz.",
        "Ajouter le reste du beurre et la crème, et cuire 3 minutes.",
        "Servir avec le riz."],
       storage="Se garde 5 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("nargisi-kofta-oeufs-boeuf-sauce-tomate", "Nargisi kofta, œufs enrobés de bœuf épicé en sauce tomate",
       "Le plat de fête des cuisines mogholes, nommé d'après la fleur de narcisse qu'il rappelle une fois coupé : des œufs durs enveloppés d'une farce de bœuf haché aux épices et à la coriandre, dorés puis mijotés dans une sauce tomate à l'oignon et au yaourt. Avec du riz.",
       4, 35, 40, ["plat", "mijote", "monde"],
       ["oeuf 6 piece", "boeuf-hache 500 g", "oignon 2 piece", "ail 4 piece", "gingembre 15 g", "coriandre 20 g", "cumin 3 g", "curry 6 g",
        "cannelle 1 g", "tomate-concassee 400 g", "yaourt 1 piece", "huile-tournesol 3 tbsp", "riz-basmati 280 g"],
       ["Cuire les œufs 10 minutes, les refroidir et les écaler.",
        "Mélanger le bœuf avec un oignon râpé et pressé, la moitié de l'ail, la coriandre hachée, le cumin et du sel, puis envelopper chaque œuf d'une couche régulière de farce.",
        "Dorer les koftas dans l'huile, 8 minutes, en les tournant, et les réserver.",
        "Faire revenir l'autre oignon haché, 8 minutes, puis le reste d'ail, le gingembre, le curry et la cannelle, 1 minute, la tomate et le yaourt, et cuire 10 minutes ; remettre les koftas et mijoter 15 minutes ; cuire le riz.",
        "Couper les koftas en deux et les servir dans la sauce avec le riz."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("dopiaza-poulet-oignons", "Dopiaza de poulet, curry « aux deux oignons »",
       "Le curry dont le nom signifie « deux fois des oignons » : une partie fondue dans la sauce avec la tomate, le gingembre et les épices, l'autre ajoutée en gros pétales à la fin pour rester douce et croquante, autour de morceaux de poulet. Avec du riz.",
       4, 20, 40, ["plat", "mijote", "monde", "economique"],
       ["poulet-haut-cuisse 700 g | désossés", "oignon 4 piece", "ail 4 piece", "gingembre 15 g", "tomate-concassee 300 g", "yaourt 1 piece",
        "cumin 3 g", "curry 6 g", "curcuma 2 g", "cannelle 1 g", "laurier 2 piece", "huile-tournesol 3 tbsp", "riz-basmati 280 g"],
       ["Émincer deux oignons et couper les deux autres en gros pétales.",
        "Faire dorer les oignons émincés dans l'huile, 12 minutes, jusqu'à ce qu'ils soient bruns, puis l'ail, le gingembre, le laurier et les épices, 1 minute.",
        "Ajouter le poulet en morceaux, 5 minutes, puis la tomate et le yaourt, et mijoter 15 minutes à couvert.",
        "Ajouter les pétales d'oignon et cuire 8 minutes à découvert, jusqu'à ce qu'ils soient tendres mais encore croquants ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("saumon-tikka-raita-riz-citron", "Saumon tikka mariné au yaourt, riz au citron et raïta",
       "Le saumon façon tandoor : des pavés marinés dans le yaourt, le gingembre, l'ail et les épices, grillés au four jusqu'à ce qu'ils soient tachetés de brun, avec un riz au citron et au curcuma et une raïta à la menthe.",
       4, 20, 25, ["plat", "four", "monde"],
       ["saumon 600 g | en pavés", "yaourt 3 piece | dont 2 pour la raïta", "gingembre 15 g", "ail 2 piece", "paprika 4 g", "curry 4 g", "cumin 2 g",
        "jus-citron 4 tbsp", "riz-basmati 280 g", "curcuma 2 g", "beurre 15 g", "concombre 1 piece", "menthe 10 g"],
       ["Mélanger un yaourt avec le gingembre et l'ail râpés, le paprika, le curry, la moitié du jus de citron et du sel, et y mariner le saumon 30 minutes.",
        "Cuire le riz avec le curcuma et le beurre, puis l'arroser du reste de jus de citron.",
        "Préchauffer le four en position gril ; poser le saumon sur une plaque et le griller 10 à 12 minutes, jusqu'à ce qu'il soit tacheté de brun et nacré à cœur.",
        "Mélanger les autres yaourts avec le concombre râpé et pressé, la menthe hachée, le cumin et du sel.",
        "Servir le saumon avec le riz et la raïta."],
       rest=30,
       storage="Se garde 2 jours au réfrigérateur.")

recipe("ishtu-poulet-coco-kerala-pommes-de-terre", "Ishtu, ragoût blanc du Kerala au poulet, au lait de coco et au poivre",
       "Le ragoût du petit-déjeuner des fêtes au Kerala, doux et parfumé, sans tomate ni piment rouge : du poulet et des pommes de terre mijotés dans le lait de coco avec du gingembre, de l'oignon, de la cannelle, du poivre et des carottes. Avec du riz.",
       4, 20, 35, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 700 g | désossés", "lait-coco 400 ml", "pomme-de-terre 400 g", "carotte 2 piece", "oignon 2 piece", "gingembre 20 g",
        "ail 3 piece", "piment 1 g", "cannelle 2 g", "poivre 2 g", "laurier 2 piece", "huile-tournesol 2 tbsp", "riz-basmati 240 g"],
       ["Faire fondre les oignons émincés dans l'huile avec le gingembre, l'ail, la cannelle, le laurier et le poivre, 8 minutes, sans colorer.",
        "Ajouter le poulet en morceaux et le faire revenir 5 minutes.",
        "Ajouter les pommes de terre et les carottes en cubes, la moitié du lait de coco et un verre d'eau, couvrir et mijoter 20 minutes.",
        "Ajouter le reste du lait de coco et le piment, et chauffer 3 minutes sans bouillir ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur.")

# --- Petit-déjeuner et desserts ---------------------------------------------------------------

recipe("aloo-paratha-pommes-de-terre-yaourt", "Aloo paratha, pains farcis aux pommes de terre épicées, yaourt",
       "Le petit-déjeuner des matins d'hiver au Pendjab : des pains plats à la farine complète farcis d'une purée de pommes de terre au cumin, au gingembre, au piment et à la coriandre, dorés au beurre et servis avec du yaourt nature.",
       4, 35, 25, ["petit-dejeuner", "sale", "poele", "monde"],
       ["farine-complete 300 g", "eau 180 ml | tiède", "sel 4 g", "pomme-de-terre 500 g", "cumin 3 g", "gingembre 10 g", "piment 1 g",
        "coriandre 15 g", "jus-citron 1 tbsp", "beurre 40 g", "yaourt 4 piece"],
       ["Pétrir la farine, le sel et l'eau 5 minutes, jusqu'à une pâte souple, et la laisser reposer 20 minutes ; cuire les pommes de terre 20 minutes à l'eau salée.",
        "Écraser les pommes de terre avec le cumin, le gingembre râpé, le piment, la coriandre hachée, le jus de citron et du sel.",
        "Diviser la pâte en huit boules, en aplatir une, y poser une boule de farce, refermer et étaler doucement en disque.",
        "Cuire chaque paratha à la poêle, 2 minutes de chaque côté, en le badigeonnant de beurre, jusqu'à ce qu'il soit doré et tacheté.",
        "Servir chaud avec le yaourt."],
       rest=20,
       storage="Se gardent 2 jours au réfrigérateur et 2 mois au congélateur, séparés par du papier cuisson.")

recipe("kheer-riz-au-lait-amandes-raisins", "Kheer, riz au lait indien aux amandes, aux raisins et à la cannelle",
       "Le dessert des fêtes et des offrandes dans toute l'Inde : du riz basmati cuit très lentement dans le lait jusqu'à ce qu'il réduise et devienne crémeux, parfumé de cannelle, avec des amandes et des raisins secs. La cannelle remplace la cardamome.",
       6, 10, 60, ["dessert", "mijote", "monde"],
       ["riz-basmati 80 g", "lait 1200 ml", "sucre 80 g", "cannelle 2 g | ou un bâton", "amande 40 g | effilées", "raisin-sec 40 g", "beurre 10 g"],
       ["Rincer le riz et le laisser tremper 20 minutes.",
        "Porter le lait à ébullition avec la cannelle, ajouter le riz égoutté et cuire 45 minutes à feu très doux, en remuant souvent et en raclant le fond, jusqu'à ce que le lait ait réduit d'un tiers.",
        "Ajouter le sucre et les raisins et cuire 10 minutes, jusqu'à une texture crémeuse.",
        "Dorer les amandes dans le beurre, 2 minutes.",
        "Servir tiède ou froid, parsemé d'amandes."],
       rest=20,
       storage="Se garde 3 jours au réfrigérateur ; il épaissit au froid.")

recipe("gajar-halwa-carottes-lait-amandes", "Gajar halwa, fondant de carottes au lait et aux amandes",
       "Le dessert d'hiver du nord de l'Inde, quand les carottes rouges envahissent les marchés : des carottes râpées cuites longuement dans le lait jusqu'à ce qu'il s'évapore, puis rôties au beurre avec du sucre, de la cannelle, des amandes et des raisins.",
       6, 20, 60, ["dessert", "mijote", "monde"],
       ["carotte 800 g", "lait 700 ml", "sucre 100 g", "beurre 40 g", "cannelle 1 g", "amande 40 g", "raisin-sec 30 g"],
       ["Éplucher et râper finement les carottes.",
        "Les cuire avec le lait à feu moyen, 40 minutes, en remuant souvent, jusqu'à ce que presque tout le lait se soit évaporé.",
        "Ajouter le beurre et le sucre et cuire 12 minutes en remuant, jusqu'à ce que le mélange se détache des parois et brille.",
        "Ajouter la cannelle, les raisins et les amandes concassées, et cuire 3 minutes.",
        "Servir chaud ou tiède."],
       storage="Se garde 5 jours au réfrigérateur et 2 mois au congélateur.")
