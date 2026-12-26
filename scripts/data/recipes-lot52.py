# Cinquante-deuxième lot de recettes originales — exécuté par scripts/generate-recipes-lot52.py.
# Corée (tag « monde ») : 18 plats, 1 petit-déjeuner et 3 desserts, pour porter la région de 28
# à 50 recettes (bibimbap, bulgogi, japchae, kimchi jjigae, sundubu, samgyeopsal, bossam,
# galbi-jjim, dakgalbi, jeyuk, budae jjigae, kimchi maison et kimchi bokkeumbap, pajeon, hotteok
# et quelques autres existent déjà).
# Les gâteaux de riz (tteok), les haricots mungo, l'algue wakame, la pâte de haricots noirs
# (chunjang) et le piment coréen en poudre (gochugaru) manquent au catalogue : on écarte les
# plats qui en dépendent, et le piment et le gochujang remplacent le gochugaru.
# Aucun nouvel ingrédient.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Plats ------------------------------------------------------------------------------------

recipe("kimbap-boeuf-oeuf-epinards", "Kimbap au bœuf, à l'omelette et aux légumes",
       "Les rouleaux de riz coréens des pique-niques et des boîtes à déjeuner : du riz assaisonné à l'huile de sésame, roulé dans une feuille d'algue autour de bœuf sauté au soja, d'omelette, d'épinards, de carotte et de concombre, puis coupé en tranches.",
       4, 45, 25, ["plat", "monde", "lunch-box"],
       ["riz-rond 400 g", "nori 6 piece", "boeuf-hache 300 g", "sauce-soja 3 tbsp", "sucre 10 g", "ail 2 piece", "oeuf 4 piece",
        "epinard 200 g", "carotte 2 piece", "concombre 1 piece", "huile-sesame 3 tbsp", "graine-sesame 10 g", "huile-tournesol 1 tbsp"],
       ["Cuire le riz, puis le mélanger encore chaud avec la plus grande partie de l'huile de sésame, les graines de sésame et du sel, et le laisser tiédir.",
        "Faire sauter le bœuf avec l'ail, la sauce soja et le sucre, 6 minutes, jusqu'à ce qu'il soit sec et brillant.",
        "Cuire les œufs battus en omelette fine dans l'huile, 3 minutes, et la couper en bandes ; blanchir les épinards 1 minute, les presser et les assaisonner du reste d'huile de sésame ; tailler la carotte et le concombre en bâtonnets et faire revenir la carotte 2 minutes.",
        "Étaler une fine couche de riz sur une feuille d'algue, en laissant une bande libre en haut, aligner les garnitures et rouler bien serré.",
        "Badigeonner les rouleaux d'un peu d'huile de sésame et les couper en tranches au couteau mouillé."],
       storage="Se garde 1 jour au réfrigérateur, bien filmé ; le riz durcit au froid, sortir 20 minutes avant.")

recipe("yukgaejang-soupe-boeuf-poireau-pimentee", "Yukgaejang, soupe coréenne pimentée au bœuf effiloché et aux poireaux",
       "La soupe rouge et brûlante que les Coréens mangent pour transpirer en plein été : du bœuf cuit longuement puis effiloché, avec des poireaux, des pousses de soja et des champignons, dans un bouillon relevé de piment, d'ail et d'huile de sésame. Avec du riz.",
       4, 25, 120, ["soupe", "plat", "mijote", "monde"],
       ["boeuf-paleron 600 g", "eau 2000 ml", "poireau 2 piece", "pousse-soja 200 g", "champignon 200 g", "ail 5 piece", "piment 4 g",
        "gochujang 30 g", "sauce-soja 3 tbsp", "huile-sesame 2 tbsp", "oeuf 2 piece", "riz 280 g"],
       ["Cuire le bœuf dans l'eau, 1 heure 30 à frémissement, en écumant, jusqu'à ce qu'il soit tendre ; le retirer et garder le bouillon.",
        "Effilocher le bœuf et le mélanger avec l'ail pilé, le piment, le gochujang, la sauce soja et l'huile de sésame.",
        "Remettre le bœuf assaisonné dans le bouillon avec les poireaux en tronçons et les champignons, et cuire 20 minutes.",
        "Ajouter les pousses de soja, cuire 5 minutes, puis verser les œufs battus en filet sans remuer, 1 minute ; cuire le riz.",
        "Servir la soupe très chaude avec le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur, sans les pousses de soja.")

recipe("kimchi-mandu-raviolis-porc-tofu", "Kimchi mandu, raviolis coréens au porc, au kimchi et au tofu",
       "Les raviolis qu'on prépare en famille pour le Nouvel An coréen : une pâte fine maison farcie de porc haché, de kimchi pressé, de tofu émietté et de vermicelles, pochés puis dorés à la poêle et trempés dans une sauce soja au vinaigre.",
       4, 60, 20, ["plat", "poele", "monde", "batch-cooking"],
       ["farine 300 g", "eau 150 ml", "sel 3 g", "porc 400 g | haché", "kimchi 200 g | pressé", "tofu 200 g | ferme", "vermicelle-soja 40 g",
        "ail 2 piece", "gingembre 10 g", "huile-sesame 2 tbsp", "sauce-soja 4 tbsp | dont 3 pour la sauce", "vinaigre 2 tbsp", "huile-tournesol 2 tbsp"],
       ["Pétrir la farine, le sel et l'eau 8 minutes, jusqu'à une pâte lisse, et la laisser reposer 30 minutes sous un film.",
        "Tremper les vermicelles 10 minutes dans l'eau chaude et les hacher ; presser le kimchi et le tofu dans un linge, puis mélanger avec le porc, l'ail, le gingembre, l'huile de sésame et un peu de sauce soja.",
        "Étaler la pâte finement, découper des disques, garnir d'une cuillerée de farce et refermer en demi-lune en pinçant les bords.",
        "Pocher les raviolis 6 minutes à l'eau bouillante, puis les dorer à la poêle dans l'huile, 3 minutes de chaque côté.",
        "Servir avec le reste de sauce soja mélangé au vinaigre."],
       rest=30,
       storage="Crus, ils se congèlent 3 mois à plat ; cuire sans décongeler en comptant 3 minutes de plus.")

recipe("dakjuk-porridge-riz-poulet-gingembre", "Dakjuk, porridge coréen de riz au poulet et au gingembre",
       "Le réconfort des jours de fatigue en Corée : du riz cuit longuement dans un bouillon de poulet jusqu'à devenir crémeux, avec le poulet effiloché, du gingembre, de l'ail, de la carotte et des champignons, assaisonné au dernier moment d'huile de sésame et de ciboulette.",
       4, 20, 75, ["plat", "soupe", "mijote", "monde"],
       ["poulet-haut-cuisse 700 g", "riz-rond 200 g", "eau 1800 ml", "gingembre 20 g", "ail 4 piece", "oignon 1 piece", "carotte 1 piece",
        "champignon 150 g", "huile-sesame 2 tbsp", "sauce-soja 2 tbsp", "ciboulette 10 g", "graine-sesame 5 g"],
       ["Cuire le poulet dans l'eau avec le gingembre en tranches, l'ail et l'oignon, 35 minutes à frémissement ; retirer le poulet, l'effilocher et filtrer le bouillon.",
        "Rincer le riz, le faire revenir 3 minutes dans l'huile de sésame, jusqu'à ce qu'il devienne nacré.",
        "Verser le bouillon et cuire 30 minutes à feu doux en remuant souvent, jusqu'à ce que le riz éclate et que le porridge soit crémeux.",
        "Ajouter la carotte et les champignons en petits dés et le poulet, et cuire 10 minutes ; assaisonner de sauce soja.",
        "Servir parsemé de ciboulette et de graines de sésame."],
       storage="Se garde 3 jours au réfrigérateur ; il épaissit au froid, détendre d'un peu d'eau en réchauffant.")

recipe("kimchi-jeon-galettes-kimchi-porc", "Kimchi jeon, galettes croustillantes au kimchi et au porc",
       "La galette des jours de pluie en Corée, quand le bruit de la poêle rappelle celui de l'averse : une pâte légère mêlée de kimchi bien fermenté et de son jus, d'oignon et de fines lamelles de poitrine de porc, dorée jusqu'à ce que les bords croustillent. Avec une sauce soja vinaigrée.",
       4, 20, 25, ["plat", "poele", "monde", "economique", "anti-gaspi"],
       ["kimchi 350 g | bien fermenté, avec son jus", "porc-poitrine 250 g | en fines lamelles", "farine 200 g", "fecule-mais 30 g", "eau 250 ml | glacée",
        "oeuf 2 piece", "oignon 1 piece", "ciboulette 15 g", "huile-tournesol 4 tbsp", "sauce-soja 3 tbsp", "vinaigre 1 tbsp", "salade 1 piece"],
       ["Couper le kimchi en petits morceaux, émincer l'oignon et tailler la ciboulette en tronçons.",
        "Fouetter la farine, la fécule, les œufs et l'eau glacée, jusqu'à une pâte fluide, puis ajouter le kimchi et son jus, l'oignon et la ciboulette.",
        "Dorer le porc dans un peu d'huile, 4 minutes, puis le répartir dans la poêle et verser une louche de pâte en l'étalant finement.",
        "Cuire 4 minutes de chaque côté avec de l'huile, jusqu'à ce que la galette soit dorée et croustillante sur les bords.",
        "Couper en parts et servir avec la sauce soja mélangée au vinaigre et la salade."],
       storage="Meilleures tout juste faites ; se gardent 1 jour, réchauffer à la poêle sans couvercle.")

recipe("dwaeji-galbi-travers-porc-poire-soja", "Dwaeji galbi, travers de porc marinés à la poire et au soja",
       "Les côtes de porc des barbecues coréens, marinées dans la poire râpée qui attendrit la viande, la sauce soja, l'ail, le gingembre et une pointe de gochujang, puis rôties jusqu'à ce qu'elles soient laquées. Avec du riz et une salade de concombre.",
       4, 25, 60, ["plat", "four", "monde"],
       ["porc-travers 800 g", "poire 1 piece", "sauce-soja 5 tbsp", "sucre-roux 20 g", "ail 5 piece", "gingembre 15 g", "gochujang 20 g",
        "huile-sesame 1 tbsp", "oignon 1 piece", "riz 240 g", "concombre 1 piece", "vinaigre 2 tbsp", "graine-sesame 5 g"],
       ["Mixer la poire, l'oignon, l'ail et le gingembre avec la sauce soja, le sucre, le gochujang et l'huile de sésame.",
        "Enrober les travers de cette marinade et les laisser au frais au moins 2 heures.",
        "Préchauffer le four à 180 °C et cuire les travers couverts 40 minutes, puis découverts 20 minutes en les arrosant, jusqu'à ce qu'ils soient laqués et tendres.",
        "Cuire le riz ; trancher le concombre finement et l'assaisonner de vinaigre, de sel et de graines de sésame.",
        "Servir les travers avec le riz et la salade de concombre."],
       rest=120,
       storage="Se gardent 3 jours au réfrigérateur ; crus et marinés, 3 mois au congélateur.")

recipe("dubu-kimchi-tofu-porc-saute", "Dubu kimchi, tofu tiède et kimchi sauté au porc",
       "Le plat qu'on partage dans les bars coréens : des tranches de tofu tiède et nature, servies autour d'un kimchi sauté avec de la poitrine de porc, de l'oignon, du gochujang et de l'huile de sésame, qu'on prend ensemble à chaque bouchée. Avec du riz.",
       4, 15, 20, ["plat", "poele", "monde", "economique"],
       ["tofu 600 g | ferme", "kimchi 400 g | bien fermenté", "porc-poitrine 300 g | en fines tranches", "oignon 1 piece", "gochujang 20 g",
        "sucre 5 g", "huile-sesame 2 tbsp", "ciboulette 10 g", "graine-sesame 5 g", "riz 240 g"],
       ["Cuire le riz ; plonger le tofu entier 5 minutes dans l'eau frémissante salée, l'égoutter et le couper en tranches épaisses.",
        "Faire dorer le porc à sec dans une poêle, 5 minutes, jusqu'à ce qu'il rende sa graisse.",
        "Ajouter l'oignon émincé et le kimchi coupé, et faire sauter 8 minutes, jusqu'à ce que le kimchi soit fondant et légèrement caramélisé.",
        "Ajouter le gochujang, le sucre et l'huile de sésame, et cuire 2 minutes.",
        "Disposer le tofu autour du kimchi sauté, parsemer de ciboulette et de graines de sésame, et servir avec le riz."],
       storage="Le kimchi sauté se garde 3 jours au réfrigérateur ; le tofu se réchauffe dans l'eau chaude.")

recipe("dak-bulgogi-poulet-soja-gingembre", "Dak bulgogi, poulet mariné au soja, à la poire et au gingembre",
       "Le bulgogi version poulet, plus doux et rapide : des hauts de cuisse marinés à la poire râpée, à la sauce soja, à l'ail et au gingembre, sautés à feu vif avec de l'oignon et de la carotte jusqu'à ce qu'ils caramélisent. Avec du riz et des feuilles de salade pour envelopper.",
       4, 20, 15, ["plat", "poele", "monde"],
       ["poulet-haut-cuisse 700 g | désossés", "poire 1 piece", "sauce-soja 4 tbsp", "sucre 15 g", "ail 4 piece", "gingembre 15 g",
        "huile-sesame 2 tbsp", "oignon 1 piece", "carotte 1 piece", "riz 280 g", "salade 1 piece", "graine-sesame 5 g"],
       ["Râper la poire et la mélanger avec la sauce soja, le sucre, l'ail pilé, le gingembre râpé et l'huile de sésame.",
        "Couper le poulet en lanières, l'enrober de marinade et le laisser au moins 30 minutes au frais.",
        "Cuire le riz.",
        "Faire sauter le poulet avec l'oignon émincé et la carotte en julienne dans une grande poêle très chaude, 10 minutes, jusqu'à ce qu'il soit cuit et caramélisé.",
        "Parsemer de sésame et servir avec le riz et les feuilles de salade."],
       rest=30,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("chamchi-deopbap-thon-oeuf-kimchi", "Chamchi deopbap, bol de riz au thon, œuf et kimchi",
       "Le bol des étudiants coréens, fait en quelques minutes avec une boîte de thon : du riz chaud garni de thon assaisonné à la mayonnaise et au soja, d'un œuf au plat, de kimchi, de concombre et de lamelles d'algue grillée.",
       4, 15, 15, ["plat", "poele", "monde", "economique"],
       ["riz 320 g", "thon-boite 400 g | égoutté", "mayonnaise 60 g", "sauce-soja 2 tbsp", "oeuf 4 piece", "kimchi 200 g", "concombre 1 piece",
        "nori 2 piece", "huile-sesame 1 tbsp", "huile-tournesol 1 tbsp", "graine-sesame 5 g"],
       ["Cuire le riz.",
        "Émietter le thon et le mélanger avec la mayonnaise, la sauce soja et l'huile de sésame.",
        "Cuire les œufs au plat dans l'huile, 4 minutes, jusqu'à ce que le blanc soit pris et le jaune coulant.",
        "Couper le concombre en dés, le kimchi en morceaux et l'algue en fines lamelles.",
        "Répartir le riz dans des bols, garnir de thon, de kimchi, de concombre et d'un œuf, et parsemer d'algue et de sésame."],
       storage="Le thon assaisonné se garde 2 jours au réfrigérateur ; assembler au moment.")

recipe("galbitang-soupe-plat-cotes-navet", "Galbitang, soupe claire de plat de côtes au navet et aux vermicelles",
       "La soupe des mariages coréens : un bouillon limpide et profond obtenu en cuisant longuement du plat de côtes de bœuf avec du navet, de l'oignon et de l'ail, servi avec la viande qui se détache de l'os, des vermicelles et un œuf. Avec du riz.",
       4, 20, 150, ["soupe", "plat", "mijote", "monde"],
       ["boeuf-plat-cotes 700 g", "eau 2500 ml", "navet 400 g", "oignon 1 piece", "ail 6 piece", "gingembre 10 g", "sauce-soja 3 tbsp",
        "vermicelle-soja 80 g", "oeuf 2 piece", "ciboulette 10 g", "riz 200 g"],
       ["Faire tremper le plat de côtes 1 heure dans l'eau froide, puis le blanchir 5 minutes à l'eau bouillante et le rincer.",
        "Le cuire dans l'eau avec l'oignon, l'ail et le gingembre, 2 heures à frémissement, en écumant ; ajouter le navet en gros morceaux pour les 40 dernières minutes.",
        "Retirer l'oignon et le gingembre, dégraisser le bouillon et l'assaisonner de sauce soja et de sel ; cuire le riz.",
        "Tremper les vermicelles 10 minutes dans l'eau chaude ; cuire les œufs en omelette fine et la couper en lanières.",
        "Servir la viande et le navet dans le bouillon très chaud, avec les vermicelles, l'omelette, la ciboulette et le riz."],
       rest=60,
       storage="Se garde 4 jours au réfrigérateur ; la graisse figée se retire facilement à froid.")

recipe("gamjatang-porc-pommes-de-terre-chou", "Gamjatang, ragoût pimenté d'échine de porc aux pommes de terre",
       "Le ragoût qu'on mange tard le soir à Séoul : de l'échine de porc mijotée jusqu'à fondre dans un bouillon rouge au gochujang, au miso et à l'ail, avec des pommes de terre entières, du chou et des graines de sésame. Le miso remplace la pâte doenjang.",
       4, 25, 120, ["plat", "mijote", "monde", "batch-cooking"],
       ["porc-epaule 900 g | en gros morceaux", "eau 1800 ml", "pomme-de-terre 700 g", "chou-chinois 400 g", "oignon 1 piece", "ail 6 piece",
        "gingembre 15 g", "gochujang 40 g", "miso 30 g", "piment 2 g", "sauce-soja 2 tbsp", "graine-sesame 15 g", "ciboulette 10 g"],
       ["Blanchir le porc 5 minutes à l'eau bouillante et le rincer.",
        "Le cuire dans l'eau avec l'oignon, le gingembre et la moitié de l'ail, 1 heure à frémissement.",
        "Délayer le gochujang, le miso, le piment, la sauce soja et le reste d'ail pilé avec une louche de bouillon et verser dans la cocotte.",
        "Ajouter les pommes de terre pelées et mijoter 35 minutes, puis le chou en gros morceaux, 15 minutes, jusqu'à ce que la viande se détache et que les pommes de terre soient tendres.",
        "Servir parsemé de graines de sésame écrasées et de ciboulette."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("dongeurang-ttaeng-galettes-porc-tofu", "Dongeurang ttaeng, petites galettes de porc et de tofu à l'œuf",
       "Les petites galettes dorées des tables de fête coréennes : un mélange de porc haché, de tofu, de carotte, d'oignon et de ciboulette façonné en palets, passé dans la farine et l'œuf battu, et poêlé doucement. Avec du riz et des épinards au sésame.",
       4, 30, 25, ["plat", "poele", "monde", "lunch-box"],
       ["porc 400 g | haché", "tofu 250 g | ferme", "carotte 1 piece", "oignon 1 piece", "ciboulette 15 g", "ail 2 piece", "sauce-soja 2 tbsp",
        "farine 40 g", "oeuf 3 piece", "huile-tournesol 3 tbsp", "riz 240 g", "epinard 300 g", "huile-sesame 1 tbsp"],
       ["Presser le tofu dans un linge et l'émietter, puis le mélanger au porc avec la carotte, l'oignon et la ciboulette hachés finement, l'ail, la sauce soja et du poivre.",
        "Façonner de petits palets aplatis, les fariner légèrement et les passer dans les œufs battus.",
        "Les cuire à la poêle dans l'huile à feu moyen, 4 minutes de chaque côté, jusqu'à ce qu'ils soient dorés et cuits à cœur.",
        "Cuire le riz ; blanchir les épinards 1 minute, les presser et les assaisonner d'huile de sésame et de sel.",
        "Servir les galettes avec le riz et les épinards."],
       storage="Se gardent 3 jours au réfrigérateur et 2 mois au congélateur ; se mangent aussi froides.")

recipe("gochujang-jjigae-porc-pommes-de-terre-courgette", "Gochujang jjigae, ragoût de porc, pommes de terre et courgette au gochujang",
       "Le ragoût rouge des repas de semaine en Corée : du porc saisi puis mijoté dans un bouillon au gochujang avec des pommes de terre, de la courgette, de l'oignon et du tofu, jusqu'à ce que la sauce épaississe un peu grâce à l'amidon. Avec du riz.",
       4, 20, 35, ["plat", "mijote", "monde", "economique"],
       ["porc-epaule 450 g | en fines tranches", "pomme-de-terre 400 g", "courgette 1 piece", "oignon 1 piece", "tofu 250 g | ferme",
        "gochujang 50 g", "sauce-soja 1 tbsp", "ail 3 piece", "piment 1 g", "eau 800 ml", "huile-tournesol 1 tbsp", "riz 280 g"],
       ["Saisir le porc dans l'huile, 5 minutes, puis ajouter l'ail et le gochujang, et faire revenir 1 minute.",
        "Verser l'eau, ajouter les pommes de terre en morceaux et l'oignon, et mijoter 15 minutes.",
        "Ajouter la courgette en demi-rondelles, le tofu en cubes, le piment et la sauce soja, et cuire 10 minutes, jusqu'à ce que les pommes de terre soient tendres et la sauce légèrement épaissie ; cuire le riz.",
        "Goûter et ajuster le sel.",
        "Servir bouillant avec le riz."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("jjamppong-soupe-nouilles-fruits-de-mer", "Jjamppong, soupe de nouilles pimentée aux fruits de mer",
       "La soupe sino-coréenne des restaurants de livraison : un bouillon rouge et fumé au piment, à l'ail et au gingembre, plein de moules, de crevettes, de porc, de chou et de poireau sautés à feu vif, versé sur des nouilles.",
       4, 25, 25, ["plat", "soupe", "monde"],
       ["nouilles-oeufs 320 g", "moule 600 g", "crevette 250 g | décortiquées", "porc 150 g | en lamelles", "chou-chinois 300 g", "poireau 1 piece",
        "oignon 1 piece", "carotte 1 piece", "ail 4 piece", "gingembre 10 g", "piment 5 g", "sauce-soja 3 tbsp", "huile-tournesol 3 tbsp",
        "bouillon-volaille 1 piece", "eau 1500 ml"],
       ["Faire revenir l'ail, le gingembre et le poireau dans l'huile très chaude, 1 minute, puis le porc, 2 minutes, et le piment, 30 secondes, sans le brûler.",
        "Ajouter l'oignon, la carotte et le chou émincés, et faire sauter 4 minutes à feu vif, jusqu'à ce qu'ils soient légèrement grillés.",
        "Verser l'eau, le bouillon et la sauce soja, porter à ébullition et cuire 8 minutes.",
        "Ajouter les moules et les crevettes, couvrir et cuire 4 minutes, jusqu'à ce que les moules s'ouvrent ; cuire les nouilles à part.",
        "Répartir les nouilles dans de grands bols et verser la soupe dessus."],
       storage="Meilleure tout juste faite ; le bouillon sans les nouilles se garde 1 jour au réfrigérateur.")

recipe("tangsuyuk-porc-croustillant-aigre-doux", "Tangsuyuk, porc croustillant sauce aigre-douce aux légumes",
       "Le plat sino-coréen des grandes occasions : des lanières de porc enrobées d'une pâte à la fécule frites deux fois pour rester croustillantes, nappées d'une sauce aigre-douce brillante au vinaigre, avec carotte, concombre, oignon et pomme. Avec du riz.",
       4, 30, 30, ["plat", "poele", "monde"],
       ["porc 500 g | filet ou échine, en lanières", "fecule-mais 100 g", "oeuf 1 piece", "sauce-soja 2 tbsp", "gingembre 10 g", "huile-tournesol 80 ml | pour la friture à la poêle",
        "carotte 1 piece", "concombre 1 piece", "oignon 1 piece", "pomme 1 piece", "vinaigre 5 tbsp", "sucre 50 g", "eau 300 ml", "riz 280 g"],
       ["Couper le porc en lanières, le mariner 15 minutes avec la sauce soja et le gingembre râpé, puis l'enrober d'une pâte faite de la plus grande partie de la fécule, de l'œuf et d'un peu d'eau.",
        "Frire le porc en deux fois dans l'huile chaude d'une grande poêle, 4 minutes, l'égoutter, puis le frire une seconde fois 2 minutes, jusqu'à ce qu'il soit doré et très croustillant.",
        "Cuire l'eau avec le sucre et le vinaigre, ajouter la carotte, l'oignon, le concombre et la pomme en morceaux, et cuire 3 minutes.",
        "Lier la sauce avec le reste de fécule délayé dans un peu d'eau froide, 1 minute, jusqu'à ce qu'elle soit brillante ; cuire le riz.",
        "Servir le porc nappé de sauce au dernier moment, avec le riz."],
       rest=15,
       storage="Meilleur tout juste fait ; le porc se recroustille 8 minutes au four à 200 °C.")

recipe("dak-kkochi-brochettes-poulet-gochujang", "Dak kkochi, brochettes de poulet et de poireau glacées au gochujang",
       "Les brochettes des marchés de nuit coréens : des morceaux de haut de cuisse et de poireau grillés, badigeonnés à plusieurs reprises d'une sauce au gochujang, au miel, à la sauce soja et à l'ail jusqu'à être laqués. Avec du riz et une salade de chou.",
       4, 25, 20, ["plat", "four", "monde"],
       ["poulet-haut-cuisse 750 g | désossés", "poireau 2 piece", "gochujang 50 g", "miel 3 tbsp", "sauce-soja 3 tbsp", "ail 3 piece",
        "gingembre 10 g", "huile-sesame 1 tbsp", "riz 280 g", "chou-chinois 250 g", "vinaigre 2 tbsp", "graine-sesame 5 g"],
       ["Mélanger le gochujang, le miel, la sauce soja, l'ail, le gingembre et l'huile de sésame.",
        "Couper le poulet en gros cubes et le poireau en tronçons, et les enfiler en alternance sur des brochettes ; les enrober d'un tiers de la sauce et laisser 20 minutes.",
        "Cuire sous le gril du four, 15 à 18 minutes, en retournant et en badigeonnant deux fois du reste de sauce, jusqu'à ce que le poulet soit laqué et cuit à cœur.",
        "Cuire le riz ; émincer le chou et l'assaisonner de vinaigre, de sel et de sésame.",
        "Servir les brochettes avec le riz et la salade de chou."],
       rest=20,
       storage="Se gardent 2 jours au réfrigérateur.")

recipe("saeu-bokkeumbap-riz-saute-crevettes", "Saeu bokkeumbap, riz sauté coréen aux crevettes et à l'œuf",
       "Le riz sauté des cantines coréennes : du riz de la veille sauté à feu vif avec des crevettes, des œufs brouillés, de la carotte, de la courgette et de l'oignon, relevé de sauce soja, d'huile de sésame et d'une pointe de gochujang. Avec du kimchi.",
       4, 15, 15, ["plat", "poele", "monde", "anti-gaspi"],
       ["riz-cuit-sachet 800 g | ou riz de la veille", "crevette 400 g | décortiquées", "oeuf 4 piece", "carotte 1 piece", "courgette 1 piece",
        "oignon 1 piece", "ail 3 piece", "sauce-soja 3 tbsp", "gochujang 15 g", "huile-sesame 1 tbsp", "huile-tournesol 3 tbsp", "kimchi 200 g",
        "ciboulette 10 g"],
       ["Brouiller les œufs dans un peu d'huile, 2 minutes, et les réserver.",
        "Saisir les crevettes avec l'ail dans un peu d'huile, 3 minutes, jusqu'à ce qu'elles soient roses, et les réserver.",
        "Faire sauter l'oignon, la carotte et la courgette en petits dés dans le reste d'huile, 4 minutes.",
        "Ajouter le riz, la sauce soja et le gochujang et faire sauter 5 minutes à feu vif, jusqu'à ce que le riz soit chaud et légèrement grillé, puis remettre les œufs et les crevettes.",
        "Arroser d'huile de sésame, parsemer de ciboulette et servir avec le kimchi."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer à la poêle.")

recipe("kare-raiseu-curry-coreen-porc-legumes", "Kare raiseu, curry coréen au porc, pommes de terre et carottes",
       "Le curry jaune des cantines scolaires coréennes, doux et épais, que les enfants adorent : du porc, des pommes de terre, des carottes et de l'oignon mijotés dans une sauce au curry liée à la farine, nappée sur du riz.",
       4, 20, 35, ["plat", "mijote", "monde", "economique"],
       ["porc-epaule 450 g | en cubes", "pomme-de-terre 400 g", "carotte 2 piece", "oignon 2 piece", "courgette 1 piece", "curry 12 g",
        "farine 30 g", "beurre 20 g", "eau 800 ml", "sauce-soja 1 tbsp", "huile-tournesol 1 tbsp", "riz 280 g"],
       ["Faire dorer le porc dans l'huile, 6 minutes, puis les oignons émincés, 5 minutes.",
        "Ajouter les pommes de terre et les carottes en cubes et l'eau, et mijoter 20 minutes ; ajouter la courgette pour les 5 dernières minutes.",
        "Faire fondre le beurre, ajouter la farine et le curry, et cuire 2 minutes en remuant, jusqu'à un roux parfumé.",
        "Délayer le roux avec une louche de bouillon, le verser dans la cocotte avec la sauce soja et cuire 5 minutes, jusqu'à ce que la sauce soit épaisse ; cuire le riz.",
        "Servir le curry nappé sur le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("kimchi-jjim-porc-braise-kimchi-entier", "Kimchi jjim, porc braisé longuement dans le kimchi entier",
       "Le braisé qui sauve un vieux kimchi trop acide : des quarts de chou fermenté laissés entiers, couchés sur de l'échine de porc et mijotés doucement avec de l'oignon, de l'ail et un peu de gochujang, jusqu'à ce que le chou soit fondant et la viande se détache. On découpe le chou aux ciseaux à table. Avec du riz.",
       4, 15, 70, ["plat", "mijote", "monde", "anti-gaspi"],
       ["kimchi 600 g | bien fermenté, en quarts entiers, avec son jus", "porc-epaule 700 g | en tranches épaisses", "oignon 1 piece", "ail 4 piece",
        "gochujang 15 g", "sucre 5 g", "eau 500 ml", "huile-sesame 1 tbsp", "ciboulette 10 g", "riz 280 g"],
       ["Disposer l'oignon émincé au fond d'une cocotte, puis le porc, et coucher les quarts de kimchi entiers par-dessus.",
        "Mélanger l'eau avec le jus du kimchi, l'ail pilé, le gochujang et le sucre, et verser dans la cocotte.",
        "Couvrir et mijoter 1 heure à feu doux, en arrosant de temps en temps, jusqu'à ce que le chou soit fondant et la viande tendre ; cuire le riz.",
        "Arroser d'huile de sésame et laisser réduire 5 minutes à découvert.",
        "Parsemer de ciboulette, découper le chou aux ciseaux à table et servir avec le riz."],
       storage="Se garde 4 jours au réfrigérateur ; meilleur réchauffé.")

# --- Petit-déjeuner et desserts ---------------------------------------------------------------

recipe("gyeran-ppang-petits-pains-oeuf", "Gyeran ppang, petits pains moelleux à l'œuf entier",
       "Le petit pain des étals d'hiver de Séoul, qu'on achète brûlant sur le chemin de l'école : une pâte sucrée et moelleuse, comme un pain au lait, cuite dans des moules avec un œuf entier dessus.",
       6, 15, 20, ["petit-dejeuner", "four", "monde"],
       ["farine 150 g", "sucre 50 g", "levure-chimique 8 g", "lait 150 ml", "beurre 40 g | fondu", "oeuf 7 piece | dont 6 entiers pour le dessus",
        "sel 1 g"],
       ["Préchauffer le four à 190 °C et beurrer six petits moules ovales ou de muffins.",
        "Fouetter un œuf avec le sucre, le lait et le beurre fondu, puis incorporer la farine, la levure et le sel, jusqu'à une pâte lisse.",
        "Remplir les moules à moitié.",
        "Casser un œuf entier sur chaque pâte et piquer le jaune d'un coup de fourchette pour qu'il ne gonfle pas.",
        "Cuire 18 à 20 minutes, jusqu'à ce que la pâte soit dorée et l'œuf pris, et servir chaud."],
       storage="Meilleurs chauds ; se gardent 1 jour au réfrigérateur, réchauffer 5 minutes au four.")

recipe("baesuk-poires-pochees-gingembre-miel", "Baesuk, poires pochées au gingembre, au miel et au poivre",
       "Le dessert-remède de l'hiver coréen, qu'on sert contre la toux : des poires pochées dans une infusion de gingembre, de cannelle et de miel, piquées de grains de poivre, servies tièdes dans leur sirop parfumé.",
       4, 15, 35, ["dessert", "mijote", "monde"],
       ["poire 4 piece", "gingembre 30 g", "miel 4 tbsp", "sucre-roux 30 g", "cannelle 2 g | ou un bâton", "poivre 1 g | en grains", "eau 800 ml",
        "noix 30 g"],
       ["Cuire l'eau avec le gingembre en tranches et la cannelle, 15 minutes à frémissement.",
        "Peler les poires, les couper en quartiers, retirer le cœur et piquer trois grains de poivre dans chaque quartier.",
        "Ajouter le miel et le sucre à l'infusion, puis les poires, et pocher 15 à 20 minutes, jusqu'à ce qu'elles soient tendres et translucides.",
        "Retirer le gingembre et laisser tiédir.",
        "Servir les poires dans leur sirop, parsemées de noix concassées."],
       storage="Se gardent 4 jours au réfrigérateur dans leur sirop ; se servent aussi froides.")

recipe("yakgwa-biscuits-miel-gingembre", "Yakgwa, petits gâteaux coréens au miel et au gingembre",
       "Les petites fleurs dorées des fêtes et des rites coréens : une pâte feuilletée à la main au miel, au gingembre et à l'huile de sésame, frite doucement jusqu'à être croustillante, puis trempée dans un sirop de miel au gingembre et à la cannelle qui la rend moelleuse au cœur.",
       8, 30, 30, ["dessert", "poele", "monde"],
       ["farine 250 g", "huile-sesame 4 tbsp", "miel 230 g | dont 150 g pour le sirop", "gingembre 25 g | dont 15 g pour le sirop", "eau 120 ml | dont 70 ml pour le sirop",
        "cannelle 1 g", "sel 1 g", "huile-tournesol 100 ml | pour la cuisson", "graine-sesame 5 g"],
       ["Préparer le sirop : cuire le miel du sirop, l'eau du sirop, le gingembre en tranches et la cannelle 5 minutes, puis le laisser tiédir.",
        "Sabler la farine et le sel avec l'huile de sésame, puis ajouter le reste du miel, le jus du gingembre restant râpé et pressé, et le reste d'eau, et rassembler sans pétrir.",
        "Étaler la pâte, la plier en deux et l'étaler à nouveau trois fois, puis l'abaisser à l'épaisseur d'un doigt et découper de petites fleurs, piquées au centre.",
        "Les cuire dans l'huile à feu doux, 15 minutes en les retournant, jusqu'à ce qu'elles gonflent et soient dorées, puis les égoutter.",
        "Les plonger encore chaudes dans le sirop au moins 2 heures, puis les égoutter et les parsemer de sésame."],
       rest=120,
       storage="Se gardent 1 semaine dans une boîte hermétique.")
