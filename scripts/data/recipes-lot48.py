# Quarante-huitième lot de recettes originales — exécuté par scripts/generate-recipes-lot48.py.
# Europe centrale et du Nord (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter
# la région de 20 à 50 recettes (goulash, paprikash, schnitzel, rouladen, Käsespätzle, Königsberger
# Klopse, gołąbki, bigos, bortsch, Stroganoff, boulettes suédoises, pytt i panna, fårikål,
# lohikeitto et stamppot existent déjà).
# La choucroute, le carvi, le raifort, le pain de seigle, le pain d'épices, les airelles, le
# tvorog et la fécule de pomme de terre manquent au catalogue : la recette le dit et propose ce
# qui s'en approche.
# Aucun nouvel ingrédient.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Pologne, Pays baltes, Russie et Ukraine --------------------------------------------------

recipe("pierogi-ruskie-lardons-mizeria", "Pierogi ruskie aux pommes de terre et au fromage frais, mizeria",
       "Les raviolis polonais du dimanche : une pâte souple farcie de purée de pommes de terre, de fromage frais et d'oignon revenu, pochés puis dorés au beurre avec des lardons. Avec la mizeria, une salade de concombre à la crème et à l'aneth.",
       4, 60, 30, ["plat", "monde"],
       ["farine 400 g", "eau 180 ml | tiède", "oeuf 1 piece", "huile-tournesol 2 tbsp", "sel 4 g", "pomme-de-terre 500 g",
        "fromage-blanc 250 g | bien égoutté", "oignon 2 piece", "lardon 150 g", "beurre 20 g", "concombre 2 piece", "creme 100 ml",
        "aneth 10 g"],
       ["Pétrir la farine, le sel, l'œuf, l'huile et l'eau 8 minutes, jusqu'à une pâte souple, et la laisser reposer 30 minutes sous un bol.",
        "Cuire les pommes de terre 20 minutes à l'eau salée, les écraser et les mélanger au fromage blanc et à un oignon haché revenu dans le beurre ; laisser refroidir.",
        "Étaler la pâte finement, découper des disques, garnir d'une cuillerée de farce et souder les bords en demi-lunes bien pincées.",
        "Pocher les pierogi en plusieurs fois dans l'eau bouillante salée, 3 minutes après qu'ils sont remontés, puis les dorer avec les lardons et l'autre oignon émincé, 5 minutes.",
        "Servir avec le concombre en fines rondelles mélangé à la crème, à l'aneth et à du sel."],
       rest=30,
       storage="Les pierogi crus se congèlent 3 mois ; cuits, ils se gardent 2 jours au réfrigérateur.")

recipe("pelmeni-boeuf-creme-aneth", "Pelmeni, petits raviolis russes au bœuf, crème et aneth",
       "Les raviolis de Sibérie, qu'on prépare par centaines et qu'on congèle pour l'hiver : une pâte fine roulée autour d'une farce de viande hachée à l'oignon, pochés dans un bouillon et servis avec de la crème, du beurre et de l'aneth. Le bœuf seul remplace ici le mélange bœuf et porc.",
       4, 60, 15, ["plat", "monde", "batch-cooking"],
       ["farine 350 g", "eau 2160 ml | dont 160 ml pour la pâte", "oeuf 1 piece", "sel 4 g", "boeuf-hache 400 g", "oignon 1 piece", "poivre 1 g",
        "bouillon-boeuf 1 piece", "beurre 20 g", "creme 150 ml", "aneth 15 g"],
       ["Pétrir la farine, l'œuf, le sel et l'eau 8 minutes, jusqu'à une pâte ferme et lisse, et la laisser reposer 30 minutes sous un film.",
        "Mélanger le bœuf avec l'oignon râpé, du sel, le poivre et un peu d'eau froide, jusqu'à une farce souple.",
        "Étaler la pâte très finement, découper des petits disques, garnir d'une noisette de farce, plier en demi-lune puis joindre les deux pointes.",
        "Porter l'eau à ébullition avec le bouillon émietté et pocher les pelmeni en plusieurs fois, 5 minutes après qu'ils sont remontés.",
        "Servir avec le beurre, la crème et l'aneth ciselé, avec un peu de bouillon."],
       rest=30,
       storage="Crus, ils se congèlent 3 mois et se cuisent sans décongeler ; cuits, 2 jours au réfrigérateur.")

recipe("grechka-sarrasin-boeuf-champignons", "Grechka, sarrasin mijoté au bœuf et aux champignons",
       "Le plat de tous les jours en Russie et en Ukraine : des grains de sarrasin grillés, cuits à l'étouffée dans le jus d'un bœuf mijoté aux oignons, aux carottes et aux champignons, jusqu'à ce qu'ils soient tendres et bien séparés.",
       4, 20, 80, ["plat", "mijote", "monde", "economique"],
       ["sarrasin 300 g", "boeuf-paleron 500 g | en petits cubes", "oignon 2 piece", "carotte 2 piece", "champignon 300 g",
        "concentre-tomate 20 g", "laurier 1 piece", "bouillon-boeuf 1 piece", "eau 900 ml", "huile-tournesol 3 tbsp", "aneth 10 g"],
       ["Dorer le bœuf dans l'huile, 8 minutes, puis ajouter les oignons et les carottes émincés, 8 minutes.",
        "Ajouter le concentré, le laurier, la moitié de l'eau et le bouillon émietté, et mijoter 45 minutes à couvert.",
        "Ajouter les champignons émincés et cuire 5 minutes ; griller à sec le sarrasin rincé, 4 minutes, jusqu'à ce qu'il sente la noisette.",
        "Verser le sarrasin dans la cocotte avec le reste d'eau, couvrir et cuire 20 minutes à feu doux, jusqu'à ce qu'il ait absorbé le liquide.",
        "Laisser reposer 5 minutes, égrener et servir parsemé d'aneth."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("poulet-kiev-beurre-ail-aneth-puree", "Poulet Kiev au beurre d'ail et d'aneth, purée",
       "Le grand classique des restaurants de Kiev et de Moscou : des filets de poulet roulés autour d'un beurre froid à l'ail et aux herbes, panés deux fois et dorés, qui libèrent leur beurre fondu à la découpe. Avec une purée.",
       4, 40, 30, ["plat", "four", "monde"],
       ["poulet-filet 4 piece", "beurre 90 g | dont 30 g pour la purée", "ail 2 piece", "aneth 10 g", "persil 10 g", "farine 50 g",
        "oeuf 2 piece", "chapelure 100 g", "huile-tournesol 60 ml", "pomme-de-terre 900 g", "lait 150 ml"],
       ["Mélanger le beurre mou réservé au poulet avec l'ail pilé, l'aneth et le persil, le façonner en quatre bâtonnets et le congeler 30 minutes.",
        "Ouvrir les filets en portefeuille, les aplatir, poser un bâtonnet de beurre, rouler serré en fermant les bords et réfrigérer 15 minutes.",
        "Paner deux fois dans la farine, l'œuf battu et la chapelure ; préchauffer le four à 190 °C.",
        "Dorer les rouleaux dans l'huile, 2 minutes de chaque côté, puis finir 18 minutes au four ; cuire les pommes de terre 20 minutes et les écraser avec le lait et le beurre.",
        "Servir aussitôt avec la purée, en prévenant que le beurre jaillit à la découpe."],
       rest=45,
       storage="Les rouleaux panés crus se congèlent 2 mois ; cuits, ils se mangent tout de suite.")

recipe("solianka-soupe-saucisse-cornichons", "Solianka, soupe russe aigre-douce aux viandes et aux cornichons",
       "La soupe épaisse des lendemains de fête : un bouillon de bœuf à la tomate avec plusieurs viandes, saucisse fumée, jambon et bœuf, des cornichons, des olives et des câpres, servie avec une rondelle de citron et de la crème.",
       4, 25, 70, ["soupe", "plat", "mijote", "monde"],
       ["boeuf-paleron 300 g | en petits cubes", "saucisse-fumee 1 piece", "jambon 4 piece", "cornichon 150 g", "olive 60 g", "capre 20 g",
        "oignon 2 piece", "concentre-tomate 40 g", "pomme-de-terre 400 g", "laurier 1 piece", "bouillon-boeuf 1 piece", "eau 1500 ml",
        "huile-tournesol 2 tbsp", "citron 1 piece | en rondelles", "creme 100 ml", "aneth 10 g"],
       ["Cuire le bœuf dans l'eau avec le bouillon et le laurier, 45 minutes à frémissement.",
        "Faire revenir les oignons émincés dans l'huile, 8 minutes, puis le concentré et les cornichons en lanières, 5 minutes.",
        "Ajouter ce mélange au bouillon avec les pommes de terre en dés, et cuire 15 minutes.",
        "Ajouter la saucisse en rondelles, le jambon en lanières, les olives et les câpres, et cuire 5 minutes.",
        "Servir avec une rondelle de citron, une cuillerée de crème et de l'aneth."],
       storage="Se garde 3 jours au réfrigérateur ; meilleure le lendemain.")

recipe("cepelinai-quenelles-pommes-de-terre-viande", "Cepelinai, grosses quenelles lituaniennes de pommes de terre farcies",
       "Le plat national de Lituanie, en forme de dirigeable : une pâte de pommes de terre crues râpées et de purée, farcie de viande hachée à l'oignon, pochée longuement et nappée d'une sauce aux lardons et à la crème. La fécule de maïs remplace la fécule de pomme de terre.",
       4, 50, 40, ["plat", "monde"],
       ["pomme-de-terre 1200 g | dont 300 g cuites en purée", "fecule-mais 40 g", "boeuf-hache 400 g", "oignon 2 piece", "lardon 120 g",
        "creme 150 ml", "poivre 1 g", "sel 8 g"],
       ["Cuire le quart des pommes de terre et les écraser ; râper finement le reste, le presser fort dans un torchon et garder la fécule déposée au fond du jus.",
        "Mélanger les pommes de terre râpées, la purée, la fécule récupérée, la fécule de maïs et du sel en une pâte homogène.",
        "Mélanger le bœuf avec un oignon râpé, du sel et le poivre ; façonner des galettes de pâte, garnir, refermer en forme de gros fuseau et lisser.",
        "Pocher dans l'eau salée frémissante, 25 minutes, sans faire bouillir ; faire dorer les lardons avec l'autre oignon haché, 8 minutes, puis ajouter la crème.",
        "Servir les cepelinai nappés de sauce aux lardons."],
       storage="Se gardent 2 jours au réfrigérateur ; réchauffer en tranches dorées à la poêle.")

# --- Hongrie, Tchéquie et Autriche ------------------------------------------------------------

recipe("lecso-saucisse-fumee-oeufs", "Lecsó, poivrons et tomates au paprika, saucisse fumée et œufs",
       "Le plat d'été de Hongrie : des poivrons et des oignons fondus avec des tomates mûres et du paprika, avec de la saucisse fumée en rondelles et des œufs brouillés dans la sauce en fin de cuisson. Avec du pain.",
       4, 20, 35, ["plat", "poele", "monde", "economique"],
       ["poivron 5 piece | jaunes de préférence", "oignon 2 piece", "tomate 5 piece", "paprika 6 g", "saucisse-fumee 2 piece",
        "huile-tournesol 2 tbsp", "oeuf 6 piece", "pain 200 g"],
       ["Faire fondre les oignons émincés dans l'huile, 8 minutes, avec la saucisse en rondelles.",
        "Ajouter les poivrons en lanières et cuire 10 minutes, jusqu'à ce qu'ils soient tendres.",
        "Hors du feu, ajouter le paprika, puis les tomates en morceaux, et cuire 12 minutes, jusqu'à ce qu'elles fondent.",
        "Verser les œufs battus et remuer doucement 3 minutes, jusqu'à ce qu'ils soient pris mais encore crémeux.",
        "Servir avec le pain."],
       storage="Le lecsó sans les œufs se garde 3 jours au réfrigérateur.")

recipe("halaszle-soupe-poisson-paprika", "Halászlé, soupe hongroise du pêcheur au paprika",
       "La soupe des bords du Danube et du lac Balaton : un bouillon rouge et parfumé d'oignons, de poivron, de tomate et de beaucoup de paprika, dans lequel on poche de gros morceaux de poisson. Le cabillaud remplace la carpe.",
       4, 20, 45, ["soupe", "plat", "monde"],
       ["cabillaud 700 g | en gros morceaux", "oignon 3 piece", "poivron 2 piece", "tomate 2 piece", "paprika 12 g", "piment 1 g",
        "bouillon-legumes 1 piece", "eau 1300 ml", "pain 250 g"],
       ["Cuire les oignons émincés, les tomates et le poivron dans l'eau avec le bouillon, 25 minutes.",
        "Mixer le bouillon en une soupe lisse et la remettre sur le feu.",
        "Ajouter le paprika et le piment, et porter à frémissement.",
        "Poser le poisson et le pocher 8 minutes, sans remuer, jusqu'à ce qu'il soit nacré.",
        "Servir très chaud avec le pain."],
       storage="Se garde 1 jour au réfrigérateur.")

recipe("rakott-krumpli-gratin-saucisse-oeufs", "Rakott krumpli, gratin hongrois de pommes de terre, œufs et saucisse",
       "Le gratin familial de Hongrie : des couches de pommes de terre, d'œufs durs et de saucisse fumée au paprika, arrosées de crème et cuites jusqu'à être dorées. Avec une salade verte.",
       4, 25, 60, ["plat", "four", "monde", "economique"],
       ["pomme-de-terre 1000 g", "oeuf 6 piece", "saucisse-fumee 1 piece", "creme 200 ml", "beurre 20 g", "paprika 3 g", "salade 1 piece"],
       ["Cuire les pommes de terre entières 20 minutes à l'eau salée et les œufs 10 minutes, puis les éplucher et les écaler.",
        "Préchauffer le four à 190 °C et beurrer un plat.",
        "Couper les pommes de terre, les œufs et la saucisse en rondelles, et les disposer en couches en salant légèrement.",
        "Mélanger la crème avec le paprika, verser sur le gratin et parsemer du reste de beurre.",
        "Cuire 35 minutes, jusqu'à ce que le dessus soit doré, et servir avec la salade."],
       storage="Se garde 3 jours au réfrigérateur ; réchauffer au four.")

recipe("svickova-boeuf-sauce-legumes-knedliky", "Svíčková, bœuf braisé sauce crémeuse aux légumes, knedlíky",
       "Le plat des dimanches de Bohême : du bœuf braisé avec des carottes, du céleri, de l'oignon et des épices, puis une sauce faite des légumes mixés avec de la crème, servie avec des knedlíky, des quenelles de pain tranchées, une gelée de fruits rouges et une rondelle de citron.",
       4, 50, 120, ["plat", "mijote", "monde"],
       ["boeuf-paleron 600 g | en un morceau", "lardon 80 g", "carotte 3 piece", "celeri-rave 300 g", "oignon 2 piece", "laurier 2 piece",
        "thym 1 g", "vinaigre 3 tbsp", "bouillon-boeuf 1 piece", "eau 600 ml", "creme 150 ml", "farine 240 g | dont 20 g pour la sauce",
        "lait 120 ml", "oeuf 1 piece", "levure-boulangere 5 g | sèche", "pain 60 g | rassis, en petits dés", "gelee-groseille 60 g",
        "citron 1 piece | en rondelles"],
       ["Dorer le bœuf avec les lardons, 8 minutes, puis ajouter les légumes en morceaux, 10 minutes, le laurier, le thym, le vinaigre, l'eau et le bouillon, et braiser 1 heure 45 à couvert.",
        "Pendant ce temps, pétrir la farine des quenelles avec le lait tiède, l'œuf, la levure et du sel, ajouter les dés de pain et laisser lever 45 minutes.",
        "Façonner deux boudins et les pocher 20 minutes dans l'eau frémissante, en les retournant à mi-cuisson, puis les trancher au fil.",
        "Retirer le bœuf et le laurier, mixer les légumes avec le jus, la farine de la sauce et la crème, et cuire 5 minutes, jusqu'à ce que la sauce nappe.",
        "Servir le bœuf tranché nappé de sauce, avec les knedlíky, une cuillerée de gelée et une rondelle de citron."],
       rest=45,
       storage="Le bœuf et sa sauce se gardent 3 jours au réfrigérateur ; les knedlíky, 2 jours.")

recipe("porc-roti-tcheque-chou-cumin", "Vepřo zelo, porc rôti à la tchèque, chou braisé et pommes de terre",
       "Le repas tchèque par excellence : de l'épaule de porc rôtie longuement à l'ail et au cumin, servie avec un chou blanc braisé aigre-doux à l'oignon et à la bière, et des pommes de terre. Le cumin remplace le carvi, et le chou frais la choucroute.",
       4, 25, 120, ["plat", "four", "monde"],
       ["porc-epaule 800 g | en un morceau", "ail 4 piece", "cumin 3 g", "biere 200 ml", "chou-vert 800 g | blanc de préférence",
        "oignon 2 piece", "vinaigre 3 tbsp", "sucre 15 g", "beurre 20 g", "pomme-de-terre 800 g"],
       ["Préchauffer le four à 170 °C ; frotter le porc d'ail pilé, de la moitié du cumin et de sel.",
        "Rôtir le porc 1 heure 45 dans un plat avec la bière, en l'arrosant de temps en temps, jusqu'à ce que la couenne soit dorée et la viande tendre.",
        "Faire fondre les oignons émincés dans le beurre, 8 minutes, puis ajouter le chou en fines lanières, le reste du cumin, le vinaigre, le sucre et un peu d'eau, et braiser 40 minutes.",
        "Cuire les pommes de terre 20 minutes à l'eau salée.",
        "Servir le porc tranché avec son jus, le chou et les pommes de terre."],
       storage="Se garde 3 jours au réfrigérateur ; le chou est meilleur réchauffé.")

recipe("kulajda-soupe-pommes-de-terre-champignons-oeuf", "Kulajda, soupe tchèque aux champignons, à l'aneth et à l'œuf poché",
       "La soupe de Bohême du Sud : des pommes de terre et des champignons cuits dans un bouillon au cumin, liés à la crème, relevés de vinaigre et de beaucoup d'aneth, avec un œuf poché dans chaque assiette.",
       4, 20, 35, ["soupe", "plat", "monde", "economique"],
       ["pomme-de-terre 600 g", "champignon 300 g", "beurre 20 g", "farine 30 g", "creme 200 ml", "vinaigre 2 tbsp", "aneth 20 g",
        "cumin 1 g", "oeuf 6 piece", "bouillon-legumes 1 piece", "eau 1100 ml", "pain 200 g"],
       ["Cuire les pommes de terre en dés dans l'eau avec le bouillon et le cumin, 15 minutes.",
        "Faire revenir les champignons émincés dans le beurre, 6 minutes, les ajouter à la soupe et cuire 5 minutes.",
        "Délayer la farine dans la crème, la verser en fouettant et cuire 5 minutes, jusqu'à ce que la soupe épaississe ; ajouter le vinaigre et l'aneth.",
        "Pocher les œufs 3 minutes dans une eau frémissante vinaigrée.",
        "Servir la soupe avec un œuf poché et du pain."],
       storage="La soupe sans les œufs se garde 2 jours au réfrigérateur.")

# --- Allemagne, Suisse et Benelux -------------------------------------------------------------

recipe("sauerbraten-boeuf-chou-rouge-pommes", "Sauerbraten, bœuf mariné au vin et au vinaigre, chou rouge aux pommes",
       "Le rôti aigre-doux de Rhénanie : du bœuf mariné une journée dans le vin rouge, le vinaigre et les aromates, braisé dans sa marinade dont on fait une sauce adoucie aux raisins secs. Avec un chou rouge aux pommes et des pommes de terre. Le sucre roux remplace le pain d'épices de la sauce.",
       4, 30, 150, ["plat", "mijote", "monde"],
       ["boeuf-paleron 800 g | en un morceau", "vin-rouge 300 ml", "vinaigre 6 tbsp", "oignon 2 piece", "carotte 2 piece", "laurier 2 piece",
        "raisin-sec 40 g", "sucre-roux 30 g | dont 15 g pour le chou", "farine 15 g", "huile-tournesol 3 tbsp", "chou-rouge 700 g", "pomme 2 piece",
        "gelee-groseille 30 g", "pomme-de-terre 800 g"],
       ["Faire mariner le bœuf dans le vin, la moitié du vinaigre, les oignons et les carottes en morceaux et le laurier, au moins 24 heures au réfrigérateur.",
        "Égoutter et sécher le bœuf, le dorer dans l'huile, 10 minutes, puis verser la marinade et braiser 2 heures à couvert, jusqu'à ce qu'il soit tendre.",
        "Cuire le chou émincé avec les pommes en dés, le reste du vinaigre, une partie du sucre, la gelée et un peu d'eau, 1 heure à couvert ; cuire les pommes de terre 20 minutes.",
        "Filtrer le jus du bœuf, ajouter les raisins, le reste du sucre et la farine délayée, et cuire 5 minutes, jusqu'à ce que la sauce nappe.",
        "Servir le bœuf tranché nappé de sauce avec le chou rouge et les pommes de terre."],
       rest=1440,
       storage="Se garde 4 jours au réfrigérateur ; le chou rouge se congèle 3 mois.")

recipe("kartoffelsuppe-saucisses", "Kartoffelsuppe, soupe allemande de pommes de terre aux saucisses",
       "La soupe épaisse des cantines et des marchés de Noël : des pommes de terre, des carottes, du poireau et du céleri cuits avec des lardons et du thym, en partie écrasés pour lier, avec des saucisses en rondelles.",
       4, 20, 40, ["soupe", "plat", "monde", "economique"],
       ["pomme-de-terre 900 g", "carotte 2 piece", "poireau 1 piece", "celeri-rave 200 g", "oignon 1 piece", "lardon 100 g",
        "saucisse 4 piece | type Francfort", "thym 1 g", "muscade 1 g", "bouillon-legumes 1 piece", "eau 1300 ml", "persil 10 g"],
       ["Faire revenir les lardons dans une marmite, 5 minutes, puis l'oignon et le poireau émincés, 5 minutes.",
        "Ajouter les pommes de terre, les carottes et le céleri en dés, l'eau, le bouillon et le thym, et cuire 25 minutes.",
        "Écraser grossièrement une partie des légumes au presse-purée pour épaissir la soupe, et parfumer de muscade.",
        "Ajouter les saucisses en rondelles et les réchauffer 5 minutes.",
        "Parsemer de persil et servir."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("zurcher-geschnetzeltes-veau-rosti", "Zürcher Geschnetzeltes, émincé de veau à la crème et aux champignons, rösti",
       "L'émincé de Zurich : de fines lanières de veau saisies très vite, nappées d'une sauce au vin blanc, à l'échalote, aux champignons et à la crème, servies avec un rösti, une galette de pommes de terre râpées dorée au beurre.",
       4, 30, 40, ["plat", "poele", "monde"],
       ["veau-escalope 600 g | en fines lanières", "champignon 300 g", "echalote 2 piece", "vin-blanc 100 ml", "creme 200 ml", "farine 10 g",
        "beurre 60 g | dont 30 g pour le rösti", "huile-tournesol 2 tbsp", "pomme-de-terre 900 g", "persil 10 g"],
       ["Cuire les pommes de terre entières 15 minutes la veille ou plusieurs heures avant, les refroidir puis les râper grossièrement.",
        "Cuire les pommes de terre râpées salées dans le beurre du rösti, en galette tassée, 12 minutes de chaque côté, jusqu'à ce qu'elle soit dorée et croustillante.",
        "Fariner légèrement le veau et le saisir dans l'huile très chaude, 2 minutes, par petites quantités, puis le retirer.",
        "Faire revenir les échalotes et les champignons dans le reste de beurre, 6 minutes, déglacer au vin, ajouter la crème et réduire 4 minutes.",
        "Remettre le veau 1 minute, sans le faire bouillir, parsemer de persil et servir avec le rösti."],
       rest=120,
       storage="L'émincé se garde 2 jours au réfrigérateur ; le rösti est meilleur tout juste fait.")

recipe("alplermagronen-macaronis-pommes-de-terre-fromage", "Älplermagronen, macaronis des alpages aux pommes de terre et au fromage",
       "Le plat des chalets suisses : des macaronis et des pommes de terre cuits ensemble, mêlés à la crème et au fromage fondu, couverts d'oignons dorés au beurre et servis, comme là-bas, avec une compote de pommes.",
       4, 15, 35, ["plat", "monde"],
       ["macaronis 300 g", "pomme-de-terre 400 g", "gruyere 150 g | râpé", "creme 150 ml", "lait 250 ml", "oignon 3 piece", "beurre 30 g",
        "muscade 1 g", "compote 300 g"],
       ["Faire dorer les oignons émincés dans le beurre, 15 minutes à feu moyen, jusqu'à ce qu'ils soient bien bruns.",
        "Cuire les pommes de terre en dés 5 minutes dans l'eau salée, ajouter les macaronis et cuire selon le paquet, puis égoutter.",
        "Chauffer la crème et le lait avec la muscade, et y fondre la moitié du fromage.",
        "Mélanger avec les pâtes et les pommes de terre, puis le reste du fromage, jusqu'à ce que tout soit bien nappé.",
        "Couvrir d'oignons dorés et servir avec la compote."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer avec un peu de lait.")

recipe("carbonnade-flamande-biere-frites", "Carbonnade flamande, bœuf à la bière brune, frites au four",
       "Le ragoût des estaminets de Flandre : du bœuf mijoté longuement avec beaucoup d'oignons et de la bière brune, épaissi par une tranche de pain tartinée de moutarde et adouci d'un peu de sucre roux. Le pain remplace ici le pain d'épices. Avec des frites, ici au four.",
       4, 25, 150, ["plat", "mijote", "monde", "batch-cooking"],
       ["boeuf-paleron 700 g | en gros cubes", "oignon 4 piece", "biere 500 ml | brune", "pain 60 g", "moutarde 20 g", "sucre-roux 20 g",
        "vinaigre 1 tbsp", "thym 1 g", "laurier 2 piece", "farine 20 g", "beurre 30 g", "pomme-de-terre 900 g", "huile-tournesol 3 tbsp"],
       ["Fariner le bœuf et le dorer dans le beurre, 10 minutes, en plusieurs fois, puis le retirer.",
        "Faire fondre les oignons émincés dans la cocotte, 15 minutes, jusqu'à ce qu'ils soient dorés.",
        "Remettre le bœuf, verser la bière, ajouter le thym, le laurier, le sucre, le vinaigre et le pain tartiné de moutarde posé dessus, et mijoter 2 heures 30 à couvert.",
        "Pendant la dernière heure, couper les pommes de terre en frites, les enrober d'huile et les cuire 35 minutes au four à 220 °C.",
        "Remuer pour que le pain fonde dans la sauce et servir avec les frites."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleure le lendemain.")

recipe("waterzooi-poulet-legumes-creme", "Waterzooi gantois, poulet et légumes dans un bouillon crémeux",
       "Le plat de Gand, entre la soupe et la blanquette : du poulet cuit doucement avec des poireaux, des carottes, du céleri et des pommes de terre, dans un bouillon lié en fin de cuisson par de la crème et des jaunes d'œufs, avec du persil et un trait de citron.",
       4, 25, 45, ["plat", "soupe", "mijote", "monde"],
       ["poulet-haut-cuisse 800 g | en morceaux", "poireau 3 piece", "carotte 3 piece", "celeri-branche 150 g", "oignon 1 piece",
        "pomme-de-terre 600 g", "beurre 20 g", "bouillon-volaille 1 piece", "eau 1200 ml", "creme 200 ml", "oeuf 2 piece | les jaunes",
        "jus-citron 1 tbsp", "persil 15 g"],
       ["Faire suer les poireaux, les carottes, le céleri et l'oignon en julienne dans le beurre, 8 minutes, sans les colorer.",
        "Ajouter le poulet, l'eau et le bouillon, et cuire 25 minutes à frémissement.",
        "Ajouter les pommes de terre en dés et cuire 15 minutes, jusqu'à ce qu'elles soient tendres.",
        "Hors du feu, fouetter la crème avec les jaunes et une louche de bouillon, la verser dans la cocotte et chauffer 3 minutes sans bouillir, jusqu'à ce que le bouillon épaississe.",
        "Ajouter le jus de citron et le persil, et servir dans des assiettes creuses."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer doucement sans bouillir.")

# --- Scandinavie ------------------------------------------------------------------------------

recipe("laxpudding-gratin-saumon-pommes-de-terre", "Laxpudding, gratin suédois de saumon et pommes de terre à l'aneth",
       "Le gratin des foyers suédois : des couches de pommes de terre, d'oignon et de saumon fumé à l'aneth, prises dans un flan aux œufs et au lait, cuites jusqu'à être dorées et servies avec du beurre fondu.",
       4, 25, 55, ["plat", "four", "monde"],
       ["saumon-fume 300 g", "pomme-de-terre 900 g", "oeuf 4 piece", "lait 400 ml", "oignon 1 piece", "aneth 20 g", "beurre 30 g",
        "poivre 1 g"],
       ["Cuire les pommes de terre entières 15 minutes, juste fermes, puis les éplucher et les couper en rondelles ; préchauffer le four à 190 °C.",
        "Faire fondre l'oignon émincé dans un peu de beurre, 6 minutes.",
        "Disposer en couches dans un plat beurré les pommes de terre, l'oignon, le saumon en lanières et l'aneth, en finissant par des pommes de terre.",
        "Battre les œufs avec le lait et le poivre, verser sur le gratin et cuire 40 minutes, jusqu'à ce que le flan soit pris et le dessus doré.",
        "Servir avec le reste du beurre fondu."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("raggmunk-galettes-pommes-de-terre-lard", "Raggmunk, galettes suédoises de pommes de terre, lard et confiture",
       "Les galettes du Nord de la Suède : des pommes de terre crues râpées dans une pâte à crêpes, cuites au beurre jusqu'à être croustillantes en dentelle, servies avec du lard poêlé et une confiture de baies. La confiture de myrtilles remplace les airelles.",
       4, 25, 30, ["plat", "poele", "monde", "economique"],
       ["pomme-de-terre 900 g", "farine 120 g", "lait 300 ml", "oeuf 2 piece", "sel 6 g", "porc-poitrine 400 g | en tranches",
        "beurre 30 g", "confiture-myrtille 120 g"],
       ["Fouetter la farine, le sel, le lait et les œufs en une pâte lisse, et la laisser reposer 15 minutes.",
        "Râper finement les pommes de terre, les presser légèrement et les mélanger à la pâte.",
        "Poêler les tranches de poitrine à sec, 4 minutes de chaque côté, jusqu'à ce qu'elles soient croustillantes, et les garder au chaud.",
        "Cuire la pâte en fines galettes dans le beurre, 3 minutes de chaque côté, jusqu'à ce qu'elles soient dorées et croustillantes.",
        "Servir les galettes avec le lard et la confiture."],
       rest=15,
       storage="Meilleures tout juste faites ; se réchauffent au four.")

recipe("flygande-jacob-poulet-banane-cacahuetes", "Flygande Jacob, gratin suédois de poulet à la crème, banane et cacahuètes",
       "Le gratin inventé à Stockholm dans les années 1970, devenu un classique des fêtes de famille : du poulet nappé d'une crème relevée de sauce chili et de curry, avec des bananes et des lardons, gratiné et couvert de cacahuètes grillées. Le ketchup et le piment remplacent la sauce chili. Avec du riz.",
       4, 20, 30, ["plat", "four", "monde"],
       ["poulet-filet 600 g | en morceaux", "lardon 120 g", "creme 200 ml", "ketchup 80 g", "piment 1 g", "curry 2 g", "banane 2 piece",
        "cacahuete 40 g | grillées, non salées", "riz 260 g"],
       ["Préchauffer le four à 200 °C ; faire dorer les lardons à sec, 5 minutes.",
        "Saisir le poulet salé dans la graisse des lardons, 4 minutes, et le disposer dans un plat avec les lardons.",
        "Fouetter la crème avec le ketchup, le piment et le curry, et la verser sur le poulet.",
        "Couvrir de bananes en rondelles et cuire 20 minutes, jusqu'à ce que la sauce bouillonne ; cuire le riz.",
        "Parsemer de cacahuètes concassées et servir avec le riz."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("stegt-flaesk-poitrine-sauce-persil", "Stegt flæsk, poitrine de porc croustillante, sauce au persil",
       "Le plat national du Danemark : des tranches de poitrine de porc poêlées jusqu'à être croustillantes, avec des pommes de terre et une généreuse sauce blanche au persil. Avec des betteraves au vinaigre.",
       4, 20, 35, ["plat", "poele", "monde"],
       ["porc-poitrine 600 g | en tranches", "pomme-de-terre 1000 g", "persil 40 g", "beurre 30 g", "farine 30 g", "lait 500 ml",
        "betterave 300 g | cuite", "vinaigre 3 tbsp", "sucre 10 g"],
       ["Couper les betteraves en tranches et les arroser du vinaigre mélangé au sucre et à du sel.",
        "Cuire les pommes de terre 20 minutes à l'eau salée.",
        "Poêler les tranches de poitrine salées à sec, 6 minutes de chaque côté, jusqu'à ce qu'elles soient dorées et croustillantes, puis les égoutter.",
        "Faire fondre le beurre, ajouter la farine, puis le lait en fouettant, et cuire 5 minutes, jusqu'à ce que la sauce épaississe ; ajouter le persil haché.",
        "Servir la poitrine avec les pommes de terre nappées de sauce et les betteraves."],
       storage="La sauce et les betteraves se gardent 2 jours ; la poitrine, au moment.")

recipe("smorrebrod-tartines-saumon-crevettes-oeufs", "Smørrebrød, tartines danoises au saumon, aux crevettes et aux œufs",
       "Les tartines ouvertes du déjeuner danois, qu'on mange au couteau et à la fourchette : du pain beurré garni de saumon fumé, de crevettes à la mayonnaise et à l'aneth, d'œufs durs, de concombre, de radis et d'oignon rouge. Le pain de campagne remplace le pain de seigle.",
       4, 30, 10, ["plat", "monde", "express"],
       ["pain 300 g | 8 tranches de pain de campagne", "beurre 30 g", "oeuf 4 piece", "crevette 200 g | cuites, décortiquées",
        "saumon-fume 150 g", "mayonnaise 60 g", "aneth 10 g", "concombre 1 piece", "radis 100 g", "oignon-rouge 1 piece", "salade 1 piece",
        "citron 1 piece | en quartiers"],
       ["Cuire les œufs 10 minutes, les refroidir, les écaler et les couper en rondelles.",
        "Mélanger les crevettes avec la mayonnaise et la moitié de l'aneth.",
        "Beurrer les tranches de pain et les couvrir d'une feuille de salade.",
        "Garnir deux tranches par personne : l'une de saumon, de concombre en fines lamelles et d'aneth, l'autre de crevettes, d'œuf et de radis.",
        "Finir d'oignon rouge en fines rondelles et servir avec le citron."],
       storage="Se préparent au moment ; les garnitures se gardent 1 jour à part.")

recipe("fiskefrikadeller-remoulade-pommes-de-terre", "Fiskefrikadeller, galettes danoises de poisson, sauce rémoulade",
       "Les boulettes de poisson du Danemark : une farce de poisson blanc mixée avec de l'oignon, de l'œuf et du lait, poêlée au beurre en galettes dorées, servie avec une rémoulade danoise aux cornichons et au curry, et des pommes de terre.",
       4, 25, 25, ["plat", "poele", "monde"],
       ["cabillaud 600 g", "oignon 1 piece", "oeuf 1 piece", "farine 40 g", "lait 100 ml", "beurre 20 g", "huile-tournesol 2 tbsp",
        "mayonnaise 80 g", "cornichon 40 g", "capre 10 g", "curry 1 g", "moutarde 5 g", "pomme-de-terre 800 g", "aneth 10 g"],
       ["Mixer le poisson avec l'oignon, l'œuf, la farine, le lait et du sel en une farce souple, et la réfrigérer 20 minutes.",
        "Hacher les cornichons et les câpres, et les mélanger à la mayonnaise, au curry et à la moutarde.",
        "Cuire les pommes de terre 20 minutes à l'eau salée et les parsemer d'aneth.",
        "Façonner la farce en galettes à la cuillère et les dorer dans le beurre et l'huile, 4 minutes de chaque côté, jusqu'à ce qu'elles soient fermes.",
        "Servir les galettes avec la rémoulade et les pommes de terre."],
       rest=20,
       storage="Se gardent 2 jours au réfrigérateur ; la rémoulade, 4 jours.")

# --- Petits-déjeuners et desserts -------------------------------------------------------------

recipe("syrniki-galettes-fromage-blanc", "Syrniki, galettes russes au fromage blanc, crème et confiture",
       "Les galettes du petit-déjeuner en Russie et en Ukraine : du fromage frais bien égoutté mêlé d'œuf, de farine et d'un peu de sucre, façonné en petits palets et doré à la poêle. Avec de la crème et de la confiture. Le fromage blanc égoutté remplace le tvorog.",
       4, 15, 15, ["petit-dejeuner", "poele", "monde"],
       ["fromage-blanc 500 g | égoutté 1 heure", "oeuf 2 piece", "farine 100 g | dont 20 g pour fariner", "sucre 40 g", "sucre-vanille 8 g",
        "huile-tournesol 3 tbsp", "creme 100 ml", "confiture-fraise 80 g"],
       ["Égoutter le fromage blanc 1 heure dans une passoire garnie d'un torchon.",
        "Mélanger le fromage avec les œufs, le sucre, le sucre vanillé, une pincée de sel et la plus grande partie de la farine, jusqu'à une pâte qui se façonne.",
        "Façonner des palets épais avec les mains farinées et les passer dans le reste de farine.",
        "Les dorer dans l'huile à feu moyen, 4 minutes de chaque côté, jusqu'à ce qu'ils soient bien dorés et cuits à cœur.",
        "Servir chaud avec la crème et la confiture."],
       rest=60,
       storage="Se gardent 2 jours au réfrigérateur ; réchauffer à la poêle.")

recipe("karjalanpiirakka-riz-beurre-oeuf", "Karjalanpiirakka, tourtelets caréliens au riz, beurre aux œufs",
       "Les petits chaussons ouverts de Carélie, sur toutes les tables de petit-déjeuner en Finlande : une pâte fine de seigle garnie d'un riz au lait épais, pincée en bateau et cuite à four très chaud, nappée de munavoi, un beurre écrasé aux œufs durs.",
       4, 40, 55, ["petit-dejeuner", "sale", "four", "monde"],
       ["farine-seigle 150 g", "farine 50 g", "eau 150 ml", "sel 4 g", "riz-rond 150 g", "lait 700 ml", "beurre 60 g | dont 40 g pour le munavoi",
        "oeuf 4 piece"],
       ["Cuire le riz dans le lait salé, 40 minutes à feu doux en remuant souvent, jusqu'à une bouillie épaisse, puis laisser tiédir.",
        "Pétrir les farines, l'eau et le sel en une pâte ferme, la diviser en douze et étaler chaque boule en disque très fin.",
        "Préchauffer le four au plus chaud ; garnir chaque disque de riz et replier les bords en les pinçant pour former des barquettes ovales.",
        "Cuire 12 à 15 minutes, jusqu'à ce que les bords soient dorés, puis badigeonner du beurre restant fondu.",
        "Écraser les œufs durs, cuits 10 minutes, avec le beurre du munavoi et du sel, et en garnir les tourtelets tièdes."],
       storage="Se gardent 2 jours au réfrigérateur et 2 mois au congélateur ; réchauffer au four.")

recipe("kaiserschmarrn-raisins-compote", "Kaiserschmarrn, crêpe impériale déchirée aux raisins, compote",
       "Le dessert des refuges autrichiens, dit-on préféré de l'empereur François-Joseph : une pâte à crêpes épaisse aux blancs montés et aux raisins secs, dorée au beurre, déchirée à la fourchette dans la poêle, caramélisée et couverte de sucre glace. Avec une compote.",
       4, 15, 15, ["dessert", "poele", "monde"],
       ["farine 150 g", "lait 300 ml", "oeuf 4 piece | blancs et jaunes séparés", "sucre 40 g", "raisin-sec 40 g", "beurre 40 g",
        "sucre-glace 20 g", "sel 1 g", "compote 300 g"],
       ["Faire gonfler les raisins 10 minutes dans de l'eau chaude et les égoutter.",
        "Fouetter la farine, le lait, les jaunes et une pincée de sel en une pâte lisse ; monter les blancs avec le sucre en neige ferme et les incorporer.",
        "Verser la pâte dans le beurre chaud d'une grande poêle, parsemer de raisins et cuire 5 minutes à feu moyen, jusqu'à ce que le dessous soit doré.",
        "Retourner en quartiers, cuire 3 minutes, puis déchirer en morceaux à deux fourchettes et caraméliser 2 minutes avec un peu de sucre glace.",
        "Servir saupoudré du reste de sucre glace avec la compote."],
       storage="Meilleur tout juste fait.")

recipe("apfelstrudel-pommes-raisins-cannelle", "Apfelstrudel, strudel viennois aux pommes, raisins et cannelle",
       "Le grand dessert des cafés de Vienne : une pâte étirée si fine qu'on lit le journal au travers, roulée autour de pommes acidulées à la cannelle, de raisins secs et de chapelure dorée au beurre, cuite jusqu'à être croustillante.",
       8, 45, 40, ["dessert", "four", "monde"],
       ["farine 200 g", "eau 100 ml | tiède", "huile-tournesol 2 tbsp", "sel 1 g", "pomme 6 piece | acidulées", "jus-citron 1 tbsp",
        "sucre 80 g", "cannelle 2 g", "raisin-sec 50 g", "chapelure 50 g", "beurre 80 g", "sucre-glace 15 g"],
       ["Pétrir la farine, l'eau, l'huile et le sel 10 minutes, jusqu'à une pâte très lisse, la huiler et la laisser reposer 30 minutes au chaud.",
        "Éplucher et émincer finement les pommes, et les mélanger au jus de citron, au sucre, à la cannelle et aux raisins ; dorer la chapelure dans une partie du beurre, 3 minutes.",
        "Étaler la pâte sur un torchon fariné puis l'étirer du dos des mains jusqu'à ce qu'elle soit presque transparente, et la badigeonner de beurre fondu.",
        "Parsemer de chapelure, répartir les pommes sur un tiers, rouler à l'aide du torchon et poser sur une plaque, soudure dessous ; préchauffer le four à 190 °C.",
        "Badigeonner du reste de beurre, cuire 35 à 40 minutes, jusqu'à ce que le strudel soit doré, et saupoudrer de sucre glace."],
       rest=30,
       storage="Se garde 2 jours à température ambiante ; réchauffer au four.")

recipe("mustikkapiirakka-tarte-myrtilles", "Mustikkapiirakka, tarte finlandaise aux myrtilles",
       "La tarte des étés finlandais, quand les forêts se couvrent de myrtilles : une pâte sablée souple tassée dans le moule, couverte de myrtilles et d'une crème à la crème fraîche, à l'œuf et à la vanille, cuite jusqu'à ce qu'elle soit prise.",
       8, 20, 35, ["dessert", "four", "monde"],
       ["farine 200 g", "beurre 100 g | mou", "sucre 120 g | dont 60 g pour la crème", "oeuf 2 piece", "levure-chimique 5 g",
        "myrtille 400 g", "creme-fraiche 200 ml", "extrait-vanille 1 tsp"],
       ["Préchauffer le four à 200 °C.",
        "Mélanger le beurre et une partie du sucre, puis un œuf, la farine et la levure, jusqu'à une pâte souple.",
        "Tasser la pâte au fond et sur les bords d'un moule beurré, et couvrir de myrtilles.",
        "Fouetter la crème fraîche avec l'autre œuf, le reste du sucre et la vanille, et verser sur les myrtilles.",
        "Cuire 30 à 35 minutes, jusqu'à ce que la crème soit prise et les bords dorés, et servir tiède ou froide."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("rote-grutze-fruits-rouges-sauce-vanille", "Rote Grütze, compote de fruits rouges, sauce à la vanille",
       "Le dessert d'été du Nord de l'Allemagne et du Danemark : des framboises, des fraises et des myrtilles cuites brièvement avec du sucre et liées à la fécule, servies froides avec une crème anglaise à la vanille.",
       6, 20, 15, ["dessert", "monde"],
       ["framboise 300 g", "fraise 300 g", "myrtille 200 g", "sucre 120 g | dont 40 g pour la sauce", "fecule-mais 30 g", "eau 200 ml",
        "lait 400 ml", "oeuf 2 piece | les jaunes", "extrait-vanille 1 tsp"],
       ["Porter l'eau à ébullition avec la plus grande partie du sucre, ajouter les fruits et cuire 3 minutes.",
        "Délayer la fécule dans un peu d'eau froide, la verser en remuant et cuire 1 minute, jusqu'à ce que la compote épaississe.",
        "Répartir dans des coupes et réfrigérer au moins 3 heures.",
        "Fouetter les jaunes avec le reste du sucre, verser le lait chaud vanillé et cuire 5 minutes à feu doux en remuant, jusqu'à ce que la crème nappe la cuillère, sans bouillir.",
        "Servir la compote froide avec la sauce à la vanille."],
       rest=180,
       storage="La compote se garde 4 jours au réfrigérateur ; la sauce, 2 jours.")
