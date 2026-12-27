# Cinquante-quatrième lot de recettes originales — exécuté par scripts/generate-recipes-lot54.py.
# Chine et Taïwan (tag « monde ») : 16 plats, 1 petit-déjeuner et 2 desserts, pour porter la
# région de 31 à 50 recettes (mapo tofu, riz cantonais, porc aigre-doux, bœuf au brocoli, poulet et
# pak choï à la sauce d'huître, omelette chinoise et quelques sautés existent déjà).
# L'anis étoilé, le poivre du Sichuan, le mélange cinq-épices, la sauce hoisin, le vin de Shaoxing,
# les haricots noirs fermentés et la pâte de sésame manquent au catalogue : la cannelle, le poivre,
# le vin blanc et le beurre de cacahuète les remplacent, et chaque recette le dit.
# Aucun nouvel ingrédient.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Plats ------------------------------------------------------------------------------------

recipe("poulet-kung-pao-cacahuetes-piment", "Poulet kung pao aux cacahuètes et au piment",
       "Le sauté le plus célèbre du Sichuan : des dés de poulet marinés, saisis à feu vif avec des piments secs, de l'ail, du gingembre et des cacahuètes grillées, liés d'une sauce sucrée, salée et vinaigrée. Le poivre remplace le poivre du Sichuan. Avec du riz.",
       4, 20, 15, ["plat", "poele", "monde"],
       ["poulet-filet 650 g", "fecule-mais 20 g", "sauce-soja 4 tbsp", "vinaigre 2 tbsp", "sucre 15 g", "cacahuete-grillee 70 g", "piment 3 g",
        "ail 3 piece", "gingembre 15 g", "ciboulette 15 g", "poivre 1 g", "huile-tournesol 3 tbsp", "riz 280 g"],
       ["Couper le poulet en dés et le mariner avec la moitié de la fécule et une partie de la sauce soja, 15 minutes ; cuire le riz.",
        "Mélanger le reste de sauce soja, le vinaigre, le sucre, le reste de fécule et un peu d'eau.",
        "Saisir le poulet dans l'huile très chaude, 5 minutes, jusqu'à ce qu'il soit doré, puis le réserver.",
        "Faire sauter les piments, l'ail, le gingembre et le poivre, 30 secondes, puis remettre le poulet, verser la sauce et cuire 1 minute, jusqu'à ce qu'elle soit brillante.",
        "Ajouter les cacahuètes et la ciboulette et servir aussitôt avec le riz."],
       rest=15,
       storage="Se garde 2 jours au réfrigérateur ; les cacahuètes ramollissent.")

recipe("hong-shao-rou-porc-braise-rouge", "Hong shao rou, porc braisé « rouge » au caramel et au soja",
       "Le plat préféré de Mao, braisé dans toutes les familles du Hunan : des cubes de porc dorés dans un caramel, puis mijotés longuement avec la sauce soja, le gingembre, la cannelle et un peu de vin, jusqu'à ce qu'ils soient laqués et fondants. L'échine remplace la poitrine pour un plat moins gras, et la cannelle l'anis étoilé. Avec du riz et du pak choï.",
       4, 20, 100, ["plat", "mijote", "monde"],
       ["porc-epaule 800 g | en cubes", "sucre-roux 40 g", "sauce-soja 5 tbsp", "vin-blanc 100 ml", "gingembre 25 g", "cannelle 2 g | ou un bâton",
        "ail 4 piece", "eau 500 ml", "huile-tournesol 1 tbsp", "riz 280 g", "pak-choi 400 g"],
       ["Blanchir le porc 3 minutes à l'eau bouillante, l'égoutter et le sécher.",
        "Faire fondre le sucre dans l'huile à feu moyen, 3 minutes, jusqu'à un caramel ambré, puis ajouter le porc et l'enrober 3 minutes.",
        "Ajouter la sauce soja, le vin, le gingembre en tranches, l'ail, la cannelle et l'eau, couvrir et mijoter 1 heure 20 à feu doux.",
        "Découvrir et laisser réduire 10 minutes à feu vif en remuant, jusqu'à ce que la sauce enrobe la viande ; cuire le riz et le pak choï 4 minutes à la vapeur.",
        "Servir le porc avec le riz et le pak choï."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("baozi-pains-vapeur-porc-chou", "Baozi, petits pains vapeur farcis au porc et au chou chinois",
       "Les brioches vapeur des petits-déjeuners et des marchés chinois : une pâte levée blanche et moelleuse refermée en plis autour d'une farce de porc haché, de chou chinois, de gingembre et de sauce soja, cuite à la vapeur. Avec une sauce soja vinaigrée.",
       4, 60, 15, ["plat", "monde", "batch-cooking"],
       ["farine 400 g", "levure-boulangere 6 g | sèche", "sucre 15 g", "lait 220 ml | tiède", "huile-tournesol 1 tbsp", "porc 450 g | haché",
        "chou-chinois 250 g", "gingembre 15 g", "ciboulette 15 g", "sauce-soja 5 tbsp | dont 2 pour la sauce", "huile-sesame 1 tbsp", "vinaigre 1 tbsp"],
       ["Pétrir la farine, la levure, le sucre, le lait et l'huile 8 minutes, jusqu'à une pâte lisse, et la laisser lever 1 heure, jusqu'à ce qu'elle double.",
        "Hacher finement le chou, le saler 10 minutes et le presser, puis le mélanger au porc, au gingembre râpé, à la ciboulette, à l'huile de sésame et à la plus grande partie de la sauce soja.",
        "Diviser la pâte en douze boules, les étaler en disques, garnir et refermer en plissant le dessus.",
        "Laisser reposer 15 minutes, puis cuire 15 minutes à la vapeur, jusqu'à ce que les pains soient gonflés et la farce cuite.",
        "Servir avec le reste de sauce soja mélangé au vinaigre."],
       rest=75,
       storage="Se gardent 3 jours au réfrigérateur et 3 mois au congélateur ; réchauffer 10 minutes à la vapeur.")

recipe("dan-dan-nouilles-porc-pimente-cacahuete", "Nouilles dan dan au porc pimenté et à la sauce cacahuète",
       "Les nouilles que les marchands du Sichuan portaient sur une palanche : des nouilles dans une sauce relevée au piment, à la sauce soja, au vinaigre et à la pâte d'arachide, garnies de porc haché croustillant et de pak choï. Le beurre de cacahuète remplace la pâte de sésame.",
       4, 15, 20, ["plat", "poele", "monde"],
       ["nouilles-oeufs 320 g", "porc 400 g | haché", "beurre-cacahuete 60 g", "sauce-soja 5 tbsp", "vinaigre 2 tbsp", "huile-sesame 1 tbsp",
        "piment 3 g", "sucre 10 g", "ail 3 piece", "gingembre 10 g", "pak-choi 300 g", "huile-tournesol 2 tbsp", "cacahuete-grillee 30 g"],
       ["Faire dorer le porc dans l'huile, 8 minutes, en l'émiettant, avec l'ail, le gingembre et une cuillerée de sauce soja, jusqu'à ce qu'il soit croustillant.",
        "Mélanger le beurre de cacahuète, le reste de sauce soja, le vinaigre, l'huile de sésame, le piment et le sucre avec un peu d'eau chaude, jusqu'à une sauce lisse.",
        "Cuire les nouilles selon le paquet, en ajoutant le pak choï pour les 2 dernières minutes.",
        "Répartir la sauce au fond des bols, puis les nouilles et le pak choï égouttés.",
        "Garnir de porc et de cacahuètes concassées, et mélanger à table."],
       storage="Meilleures tout juste faites ; le porc et la sauce se gardent 3 jours à part.")

recipe("yu-xiang-aubergines-porc-ail-gingembre", "Aubergines yu xiang au porc haché, à l'ail et au gingembre",
       "Les aubergines « au parfum de poisson » du Sichuan, qui n'en contiennent pas : des bâtonnets d'aubergine fondants, sautés avec du porc haché, de l'ail, du gingembre et du piment dans une sauce aigre-douce au vinaigre et à la sauce soja. Avec du riz.",
       4, 20, 25, ["plat", "poele", "monde", "economique"],
       ["aubergine 3 piece", "porc 300 g | haché", "ail 4 piece", "gingembre 15 g", "piment 2 g", "sauce-soja 4 tbsp", "vinaigre 2 tbsp", "sucre 15 g",
        "fecule-mais 10 g", "ciboulette 15 g", "huile-tournesol 4 tbsp", "riz 280 g", "oeuf 4 piece"],
       ["Couper les aubergines en bâtonnets, les saler 15 minutes et les sécher ; cuire le riz.",
        "Les faire dorer dans la plus grande partie de l'huile, 10 minutes, jusqu'à ce qu'elles soient fondantes, et les réserver.",
        "Faire revenir le porc dans le reste d'huile, 5 minutes, puis l'ail, le gingembre et le piment, 1 minute.",
        "Remettre les aubergines, ajouter la sauce soja, le vinaigre et le sucre, puis la fécule délayée dans un peu d'eau, et cuire 2 minutes, jusqu'à ce que la sauce soit brillante ; cuire les œufs au plat.",
        "Parsemer de ciboulette et servir avec le riz et un œuf."],
       rest=15,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("poulet-citron-cantonais-croustillant", "Poulet croustillant à la sauce citron cantonaise",
       "Le classique des restaurants cantonais : des filets de poulet enrobés d'une fine pâte à la fécule, dorés à la poêle et nappés d'une sauce brillante au jus de citron, au miel et au gingembre. Avec du riz et du brocoli.",
       4, 20, 25, ["plat", "poele", "monde"],
       ["poulet-filet 650 g", "fecule-mais 80 g | dont 10 g pour la sauce", "oeuf 1 piece", "jus-citron 6 tbsp", "citron 1 piece | le zeste", "miel 3 tbsp",
        "sucre 15 g", "gingembre 10 g", "sauce-soja 1 tbsp", "eau 150 ml", "huile-tournesol 6 tbsp", "riz 280 g", "brocoli 400 g"],
       ["Couper le poulet en lanières, les passer dans l'œuf battu salé puis dans la fécule ; cuire le riz.",
        "Dorer le poulet dans l'huile en deux fois, 4 minutes de chaque côté, jusqu'à ce qu'il soit croustillant et cuit à cœur, puis l'égoutter.",
        "Cuire le jus de citron, le zeste, le miel, le sucre, le gingembre râpé, la sauce soja et l'eau, 3 minutes, puis lier avec le reste de fécule délayé, 1 minute.",
        "Cuire le brocoli 5 minutes à la vapeur.",
        "Napper le poulet de sauce au dernier moment et servir avec le riz et le brocoli."],
       storage="Meilleur tout juste fait ; le poulet se recroustille 8 minutes au four à 200 °C.")

recipe("canard-braise-soja-gingembre-pak-choi", "Cuisses de canard braisées au soja, au gingembre et à la cannelle",
       "Le canard braisé des traiteurs du sud de la Chine : des cuisses dorées puis mijotées dans une sauce soja sucrée au gingembre, à la cannelle et à l'orange, jusqu'à ce que la chair se détache et que la peau soit laquée. La cannelle remplace l'anis étoilé. Avec du riz et du pak choï.",
       4, 15, 100, ["plat", "mijote", "monde"],
       ["canard-cuisse 1000 g | 4 cuisses", "sauce-soja 5 tbsp", "sucre-roux 30 g", "gingembre 30 g", "ail 4 piece", "cannelle 2 g | ou un bâton",
        "orange 1 piece | le zeste et le jus", "eau 500 ml", "riz 280 g", "pak-choi 400 g"],
       ["Dorer les cuisses côté peau à sec dans une cocotte, 10 minutes, jusqu'à ce que la graisse fonde, puis jeter la plus grande partie de la graisse.",
        "Ajouter la sauce soja, le sucre, le gingembre en tranches, l'ail, la cannelle, le zeste et le jus d'orange et l'eau.",
        "Couvrir et mijoter 1 heure 20 à feu doux, en retournant les cuisses à mi-cuisson.",
        "Retirer les cuisses et faire réduire la sauce 8 minutes, jusqu'à ce qu'elle soit sirupeuse ; cuire le riz et le pak choï 4 minutes à la vapeur.",
        "Napper les cuisses de sauce et servir avec le riz et le pak choï."],
       storage="Se garde 4 jours au réfrigérateur.")

recipe("poisson-vapeur-gingembre-ciboule-soja", "Poisson blanc vapeur au gingembre, à la ciboulette et à la sauce soja",
       "Le poisson des banquets cantonais, cuit à la vapeur pour rester nacré : des pavés de cabillaud couverts de fines lanières de gingembre et de ciboulette, arrosés d'huile fumante et de sauce soja sucrée au moment de servir. Avec du riz et du pak choï.",
       4, 15, 15, ["plat", "monde"],
       ["cabillaud 700 g | en pavés", "gingembre 30 g", "ciboulette 25 g", "sauce-soja 4 tbsp", "sucre 5 g", "eau 3 tbsp", "huile-tournesol 3 tbsp",
        "huile-sesame 1 tsp", "riz 280 g", "pak-choi 400 g"],
       ["Cuire le riz ; tailler le gingembre et la ciboulette en très fines lanières.",
        "Poser le poisson salé sur une assiette avec la moitié du gingembre et le cuire 8 à 10 minutes à la vapeur, jusqu'à ce qu'il soit nacré ; cuire le pak choï 4 minutes à la vapeur.",
        "Chauffer la sauce soja, le sucre et l'eau, 1 minute.",
        "Jeter le jus rendu par le poisson, le couvrir du reste de gingembre et de la ciboulette, et verser la sauce soja chaude.",
        "Chauffer l'huile et l'huile de sésame jusqu'à ce qu'elles fument, les verser sur les herbes qui grésillent et servir avec le riz et le pak choï."],
       storage="Meilleur tout juste fait.")

recipe("hui-guo-rou-porc-deux-fois-cuit-poireau", "Hui guo rou, porc « deux fois cuit » au poireau et au poivron",
       "Le porc du Sichuan qu'on « remet dans la marmite » : un morceau de porc poché entier, refroidi, tranché finement puis sauté à feu vif jusqu'à ce qu'il se recroqueville, avec du poireau, du poivron, de l'ail et une sauce pimentée au soja. Le miso remplace la pâte de fèves pimentée. Avec du riz.",
       4, 20, 45, ["plat", "poele", "monde"],
       ["porc-epaule 700 g | en un morceau", "poireau 2 piece", "poivron 2 piece", "ail 3 piece", "gingembre 15 g", "miso 30 g", "piment 3 g",
        "sauce-soja 2 tbsp", "sucre 10 g", "huile-tournesol 2 tbsp", "riz 280 g"],
       ["Pocher le porc 30 minutes à frémissement avec le gingembre, puis le laisser refroidir et le couper en tranches très fines.",
        "Cuire le riz ; couper le poireau en tronçons obliques et le poivron en morceaux.",
        "Saisir les tranches de porc dans l'huile très chaude, 4 minutes, jusqu'à ce qu'elles soient dorées et se recroquevillent.",
        "Ajouter l'ail, le miso, le piment, la sauce soja et le sucre, 1 minute, puis le poireau et le poivron, et faire sauter 3 minutes, jusqu'à ce qu'ils soient brillants mais croquants.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("boeuf-poivre-noir-poivrons-oignon", "Bœuf sauté au poivre noir, aux poivrons et à l'oignon",
       "Le sauté des cantines de Hong Kong : de fines lanières de bœuf marinées à la fécule pour rester tendres, saisies à feu vif avec des poivrons et de l'oignon dans une sauce à la sauce d'huître et au poivre noir concassé. Avec du riz.",
       4, 20, 15, ["plat", "poele", "monde"],
       ["boeuf-rumsteck 600 g", "fecule-mais 15 g", "sauce-soja 3 tbsp", "sauce-huitre 3 tbsp", "poivre 4 g | concassé", "poivron 2 piece",
        "oignon 1 piece", "ail 3 piece", "sucre 5 g", "huile-tournesol 3 tbsp", "riz 280 g"],
       ["Trancher le bœuf finement contre le grain et le mariner avec la fécule, une partie de la sauce soja et une cuillerée d'eau, 15 minutes ; cuire le riz.",
        "Saisir le bœuf dans la moitié de l'huile très chaude, 2 minutes, et le réserver.",
        "Faire sauter l'oignon et les poivrons en morceaux dans le reste d'huile, 3 minutes, puis l'ail et le poivre, 30 secondes.",
        "Remettre le bœuf avec la sauce d'huître, le reste de sauce soja et le sucre, et faire sauter 1 minute, jusqu'à ce que tout soit enrobé.",
        "Servir aussitôt avec le riz."],
       rest=15,
       storage="Se garde 2 jours au réfrigérateur.")

recipe("hua-dan-xia-ren-crevettes-oeufs-soyeux", "Crevettes aux œufs soyeux à la cantonaise, riz",
       "Le plat le plus doux des cuisines de Canton : des crevettes saisies puis enveloppées d'œufs brouillés à peine pris, crémeux et soyeux, relevés de ciboulette et d'une goutte d'huile de sésame, servis sur du riz chaud.",
       4, 15, 10, ["plat", "poele", "monde", "economique"],
       ["crevette 400 g | décortiquées", "oeuf 8 piece", "fecule-mais 10 g", "lait 60 ml", "ciboulette 20 g", "huile-sesame 1 tsp", "huile-tournesol 3 tbsp",
        "sauce-soja 2 tbsp", "riz 280 g", "pak-choi 300 g"],
       ["Cuire le riz ; cuire le pak choï 4 minutes à la vapeur et l'arroser de sauce soja.",
        "Battre les œufs avec la fécule délayée dans le lait, l'huile de sésame et du sel.",
        "Saisir les crevettes dans une partie de l'huile, 2 minutes, jusqu'à ce qu'elles soient roses, puis les ajouter aux œufs avec la ciboulette.",
        "Chauffer le reste d'huile à feu moyen, verser le mélange et le ramener doucement vers le centre à la spatule, 2 minutes, en arrêtant quand les œufs sont encore crémeux.",
        "Servir aussitôt sur le riz, avec le pak choï."],
       storage="Meilleur tout juste fait.")

recipe("san-bei-ji-poulet-trois-tasses-basilic", "San bei ji, poulet « trois tasses » au basilic à la taïwanaise",
       "Le poulet de Taïwan dont le nom vient des trois tasses d'origine, une d'huile de sésame, une de sauce soja et une de vin de riz : des morceaux de poulet mijotés avec beaucoup d'ail et de gingembre jusqu'à ce que la sauce caramélise, puis couverts de basilic. Le vin blanc remplace le vin de riz. Avec du riz.",
       4, 15, 30, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 750 g | désossés", "huile-sesame 3 tbsp", "sauce-soja 4 tbsp", "vin-blanc 100 ml", "sucre-roux 15 g", "ail 10 piece",
        "gingembre 40 g", "piment 2 g", "basilic 30 g", "riz 280 g"],
       ["Faire dorer le gingembre en tranches et les gousses d'ail entières dans l'huile de sésame à feu moyen, 4 minutes, jusqu'à ce qu'ils soient dorés et parfumés.",
        "Ajouter le poulet en morceaux et le faire dorer 6 minutes.",
        "Ajouter la sauce soja, le vin, le sucre et le piment, couvrir et mijoter 15 minutes ; cuire le riz.",
        "Découvrir et laisser réduire 5 minutes à feu vif, jusqu'à ce que la sauce soit sirupeuse et colle au poulet.",
        "Hors du feu, ajouter le basilic, mélanger jusqu'à ce qu'il flétrisse et servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur ; le basilic noircit, en ajouter de frais.")

recipe("tetes-de-lion-boulettes-porc-chou", "Têtes de lion, grosses boulettes de porc braisées au chou chinois",
       "Le plat de fête de Shanghai et de Yangzhou : de grosses boulettes tendres de porc haché au gingembre et à la sauce soja, dorées puis braisées doucement sur un lit de chou chinois, qui figure la crinière du lion. Avec du riz.",
       4, 25, 50, ["plat", "mijote", "monde"],
       ["porc 600 g | haché", "oeuf 1 piece", "fecule-mais 20 g", "gingembre 20 g", "ciboulette 15 g", "sauce-soja 5 tbsp", "vin-blanc 50 ml",
        "chou-chinois 600 g", "bouillon-volaille 1 piece", "eau 500 ml", "huile-tournesol 2 tbsp", "sucre 5 g", "riz 280 g"],
       ["Mélanger le porc avec l'œuf, la fécule, le gingembre râpé, la ciboulette, une partie de la sauce soja et le vin, en battant le mélange 3 minutes pour qu'il devienne élastique.",
        "Façonner quatre à huit grosses boulettes avec les mains mouillées et les dorer dans l'huile, 6 minutes, en les tournant.",
        "Tapisser une cocotte de la moitié du chou en larges morceaux, poser les boulettes et couvrir du reste de chou.",
        "Verser l'eau, le bouillon, le reste de sauce soja et le sucre, couvrir et braiser 40 minutes à feu doux, jusqu'à ce que le chou soit fondant ; cuire le riz.",
        "Servir les boulettes sur le chou avec un peu de bouillon et le riz."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("suan-la-tang-soupe-aigre-piquante-tofu", "Suan la tang, soupe aigre et piquante au porc, au tofu et à l'œuf",
       "La soupe pékinoise qui réchauffe l'hiver, aigre de vinaigre et piquante de poivre : un bouillon légèrement lié, plein de lanières de porc, de tofu, de champignons et de pousses de soja, avec des filaments d'œuf. Avec du riz.",
       4, 20, 20, ["soupe", "plat", "monde"],
       ["porc 300 g | en fines lanières", "tofu 300 g | ferme", "champignon 200 g", "pousse-soja 150 g", "oeuf 3 piece", "vinaigre 5 tbsp", "poivre 3 g",
        "sauce-soja 4 tbsp", "fecule-mais 30 g", "bouillon-volaille 1 piece", "eau 1500 ml", "ciboulette 15 g", "huile-sesame 1 tbsp", "riz 240 g"],
       ["Porter l'eau à ébullition avec le bouillon et la sauce soja ; cuire le riz.",
        "Ajouter le porc et les champignons émincés et cuire 5 minutes, puis le tofu en bâtonnets et les pousses de soja, 3 minutes.",
        "Lier avec la fécule délayée dans un peu d'eau froide, 1 minute, jusqu'à ce que la soupe nappe légèrement la cuillère.",
        "Verser les œufs battus en filet en remuant doucement, pour former des filaments, puis ajouter le vinaigre et le poivre hors du feu.",
        "Servir arrosé d'huile de sésame et parsemé de ciboulette, avec le riz."],
       storage="Se garde 2 jours au réfrigérateur ; ajouter le vinaigre au moment de réchauffer.")

recipe("jia-chang-tofu-porc-poivrons", "Jia chang dou fu, tofu doré braisé au porc et aux poivrons",
       "Le tofu « façon maison » des familles du Sichuan : des tranches de tofu dorées à la poêle, puis braisées quelques minutes avec du porc, des poivrons, de l'ail et une sauce soja pimentée, jusqu'à ce qu'elles boivent la sauce. Différent du mapo tofu, plus doux et sans sauce rouge. Avec du riz.",
       4, 15, 25, ["plat", "poele", "monde", "economique"],
       ["tofu 600 g | ferme", "porc 250 g | en fines lanières", "poivron 2 piece", "ail 3 piece", "gingembre 10 g", "sauce-soja 4 tbsp", "sauce-huitre 1 tbsp",
        "piment 2 g", "sucre 5 g", "fecule-mais 10 g", "huile-tournesol 4 tbsp", "eau 150 ml", "riz 280 g"],
       ["Couper le tofu en tranches épaisses, le sécher et le dorer dans la moitié de l'huile, 4 minutes de chaque côté ; cuire le riz.",
        "Faire revenir le porc dans le reste d'huile, 3 minutes, puis l'ail, le gingembre et le piment, 30 secondes.",
        "Ajouter les poivrons en morceaux, 2 minutes, puis le tofu, la sauce soja, la sauce d'huître, le sucre et l'eau.",
        "Braiser 6 minutes, puis lier avec la fécule délayée, 1 minute, jusqu'à ce que la sauce enrobe le tofu.",
        "Servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("yang-rou-chuan-brochettes-agneau-cumin", "Yang rou chuan, brochettes d'agneau au cumin et au piment du Xinjiang",
       "Les brochettes que les vendeurs ouïghours grillent dans toutes les rues de Chine : des morceaux d'agneau saupoudrés de cumin, de piment et de sel, grillés à vif jusqu'à ce que la graisse crépite. Avec des pains plats et une salade de concombre et d'oignon.",
       4, 25, 15, ["plat", "four", "monde"],
       ["agneau-gigot 700 g | en cubes", "cumin 8 g", "piment 3 g", "paprika 3 g", "huile-tournesol 2 tbsp", "graine-sesame 5 g", "pain 300 g | pains plats",
        "concombre 1 piece", "oignon-rouge 1 piece", "tomate 2 piece", "vinaigre 1 tbsp"],
       ["Écraser grossièrement la moitié du cumin et le mélanger avec le reste, le piment, le paprika et du sel.",
        "Enrober l'agneau de l'huile et de la moitié des épices, l'enfiler sur des brochettes et laisser 20 minutes.",
        "Griller sous le gril du four très chaud, 10 à 12 minutes, en retournant et en saupoudrant du reste d'épices et de sésame, jusqu'à ce que l'agneau soit doré et rosé à cœur.",
        "Couper le concombre, l'oignon rouge et les tomates, et les assaisonner de vinaigre et de sel.",
        "Servir les brochettes avec les pains réchauffés et la salade."],
       rest=20,
       storage="Se gardent 2 jours au réfrigérateur ; réchauffer rapidement à la poêle.")

# --- Petit-déjeuner et desserts ---------------------------------------------------------------

recipe("jian-bing-crepe-oeuf-ciboulette", "Jian bing, crêpe de rue à l'œuf, à la ciboulette et à la sauce soja",
       "Le petit-déjeuner des rues de Tianjin et de Pékin, cuit sous les yeux des passants pressés : une crêpe fine sur laquelle on étale un œuf, de la ciboulette et du sésame, puis une sauce soja sucrée et un peu de piment, pliée autour d'une feuille de salade et de jambon.",
       4, 15, 20, ["petit-dejeuner", "sale", "poele", "monde"],
       ["farine 160 g", "eau 300 ml", "sel 2 g", "oeuf 4 piece", "ciboulette 20 g", "graine-sesame 10 g", "sauce-soja 3 tbsp", "miel 1 tbsp",
        "piment 1 g", "jambon 160 g", "salade 1 piece", "huile-tournesol 1 tbsp"],
       ["Fouetter la farine, le sel et l'eau, jusqu'à une pâte fluide et lisse.",
        "Mélanger la sauce soja, le miel et le piment.",
        "Huiler légèrement une grande poêle, verser une louche de pâte et l'étaler très finement, puis cuire 1 minute.",
        "Casser un œuf dessus, l'étaler sur toute la surface, parsemer de ciboulette et de sésame, et cuire 1 minute, puis retourner 30 secondes.",
        "Badigeonner de sauce, garnir de jambon et de salade, plier en quatre et servir aussitôt."],
       storage="Se mange tout de suite ; la pâte se garde 1 jour au réfrigérateur.")

recipe("dan-tat-tartelettes-flan-oeuf", "Dan tat, tartelettes au flan à l'œuf de Hong Kong",
       "Les tartelettes des boulangeries et des salons de thé de Hong Kong, héritées des pasteis de Macao mais plus douces : une pâte feuilletée croustillante garnie d'un flan à l'œuf lisse et tremblotant, à peine sucré.",
       6, 25, 20, ["dessert", "four", "monde"],
       ["pate-feuilletee 1 piece", "oeuf 3 piece", "lait 150 ml", "sucre 60 g", "eau 100 ml", "sucre-vanille 8 g | un sachet"],
       ["Préchauffer le four à 200 °C ; découper la pâte en disques et en foncer douze moules à tartelettes beurrés.",
        "Dissoudre le sucre et le sucre vanillé dans l'eau chaude, puis laisser tiédir.",
        "Battre les œufs avec le lait sans faire mousser, ajouter le sirop tiède et filtrer.",
        "Remplir les tartelettes aux trois quarts.",
        "Cuire 18 à 20 minutes, jusqu'à ce que la pâte soit dorée et le flan pris mais tremblotant au centre, et laisser tiédir avant de démouler."],
       storage="Meilleures le jour même ; se gardent 2 jours au réfrigérateur.")

recipe("ma-lai-gao-gateau-vapeur-sucre-roux", "Ma lai gao, gâteau vapeur moelleux au sucre roux",
       "Le gâteau des chariots de dim sum cantonais : une génoise au sucre roux et au lait, très légère et alvéolée, cuite à la vapeur au lieu du four, servie tiède en grosses parts.",
       8, 20, 30, ["dessert", "monde"],
       ["farine 200 g", "oeuf 5 piece", "sucre-roux 150 g", "lait 120 ml", "huile-tournesol 60 ml", "levure-chimique 10 g", "sucre-vanille 8 g | un sachet"],
       ["Chemiser un moule d'environ 20 cm de papier cuisson et préparer un grand cuit-vapeur.",
        "Fouetter les œufs avec le sucre roux et le sucre vanillé, 8 minutes, jusqu'à ce que le mélange triple de volume et fasse le ruban.",
        "Incorporer délicatement la farine et la levure tamisées, puis le lait et l'huile mélangés.",
        "Verser dans le moule et cuire 30 minutes à la vapeur à feu vif, sans ouvrir, jusqu'à ce qu'une lame ressorte sèche.",
        "Démouler, laisser tiédir 10 minutes et couper en parts."],
       storage="Se garde 3 jours sous un film ; réchauffer 5 minutes à la vapeur.")
