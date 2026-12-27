# Cinquante-cinquième lot de recettes originales — exécuté par scripts/generate-recipes-lot55.py.
# Amérique du Nord et Royaume-Uni (tag « monde ») : 23 plats, 1 petit-déjeuner et 6 desserts, pour
# porter la région de 46 à 76 recettes (burgers, chilis, jambalaya, mac and cheese, King Ranch
# chicken, taco salad, poulet cajun, plat de côtes barbecue, salade César, beans on toast, pancakes,
# scones, muffins, bagels, banana bread, brownie, cookies, crumbles et cheesecakes existent déjà).
# Les palourdes, le haddock, la sauce Worcestershire, les noix de pécan, les
# canneberges, la mélasse, le golden syrup, le fromage en grains et le boudin noir manquent au
# catalogue : le cabillaud, les moules, le sirop d'érable, le sucre roux et le cheddar les
# remplacent quand c'est possible, et chaque recette le dit.
# Aucun nouvel ingrédient. Les grits utilisent la farine de maïs.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Royaume-Uni et Irlande -------------------------------------------------------------------

recipe("shepherds-pie-agneau-puree-gratinee", "Shepherd's pie, hachis d'agneau aux légumes sous une purée gratinée",
       "La tourte du berger des pubs anglais : de l'agneau haché mijoté avec des carottes, de l'oignon, du thym et un peu de tomate dans une sauce épaisse, couvert d'une purée de pommes de terre au beurre striée à la fourchette et dorée au four.",
       4, 30, 60, ["plat", "four", "monde", "batch-cooking"],
       ["agneau 600 g | épaule, hachée", "pomme-de-terre 1000 g", "carotte 2 piece", "oignon 1 piece", "celeri-branche 100 g", "concentre-tomate 30 g",
        "thym 2 g", "farine 15 g", "bouillon-boeuf 1 piece", "eau 300 ml", "beurre 30 g", "lait 120 ml", "cheddar 50 g | râpé"],
       ["Faire dorer l'agneau à sec dans une cocotte, 8 minutes, en l'émiettant, puis ajouter l'oignon, les carottes et le céleri en petits dés, 5 minutes.",
        "Ajouter la farine, le concentré et le thym, 1 minute, puis l'eau et le bouillon, et mijoter 25 minutes, jusqu'à ce que la sauce soit épaisse.",
        "Cuire les pommes de terre 20 minutes à l'eau salée et les écraser avec le beurre et le lait chaud ; préchauffer le four à 200 °C.",
        "Verser la viande dans un plat, couvrir de purée, la strier à la fourchette et parsemer de cheddar.",
        "Cuire 25 minutes, jusqu'à ce que les crêtes de purée soient bien dorées."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("fish-and-chips-four-cabillaud-sauce-tartare", "Fish and chips au four, cabillaud en pâte à la bière et sauce tartare",
       "Le repas du vendredi soir anglais, version four pour moins d'huile : des morceaux de cabillaud enrobés d'une pâte légère à la bière et dorés à la poêle, des frites épaisses rôties au four, une sauce tartare aux cornichons et des petits pois. Avec un quartier de citron.",
       4, 25, 40, ["plat", "four", "monde"],
       ["cabillaud 650 g | en pavés", "farine 120 g", "biere 160 ml | bien froide", "levure-chimique 4 g", "pomme-de-terre 1000 g", "huile-tournesol 4 tbsp",
        "mayonnaise 70 g", "cornichon 50 g", "persil 10 g", "jus-citron 1 tbsp", "petits-pois-carottes 400 g", "citron 1 piece"],
       ["Préchauffer le four à 220 °C ; couper les pommes de terre en grosses frites, les enrober de la moitié de l'huile et du sel, et les rôtir 35 à 40 minutes en les retournant, jusqu'à ce qu'elles soient dorées.",
        "Mélanger la mayonnaise avec les cornichons et le persil hachés et le jus de citron.",
        "Fouetter la farine, la levure, une pincée de sel et la bière froide, jusqu'à une pâte épaisse et lisse.",
        "Fariner le poisson, le plonger dans la pâte et le dorer dans le reste d'huile, 4 minutes de chaque côté, jusqu'à ce qu'il soit croustillant et nacré à cœur ; cuire les petits pois 5 minutes.",
        "Servir le poisson avec les frites, les petits pois, la sauce et le citron en quartiers."],
       storage="Meilleur tout juste fait.")

recipe("toad-in-the-hole-saucisses-oignons", "Toad in the hole, saucisses cuites dans une pâte soufflée, sauce à l'oignon",
       "Le plat anglais au nom farfelu, « crapaud dans le trou » : des saucisses dorées puis noyées dans une pâte à Yorkshire pudding qui gonfle et dore autour d'elles au four, servies avec une sauce brune aux oignons et des haricots verts.",
       4, 20, 45, ["plat", "four", "monde", "economique"],
       ["saucisse 5 piece", "farine 140 g", "oeuf 4 piece", "lait 250 ml", "huile-tournesol 2 tbsp", "oignon 3 piece", "beurre 20 g", "bouillon-boeuf 1 piece",
        "eau 400 ml", "fecule-mais 15 g", "moutarde 1 tbsp", "haricot-vert 400 g"],
       ["Fouetter la farine, les œufs, le lait et une pincée de sel, jusqu'à une pâte lisse, et la laisser reposer 30 minutes ; préchauffer le four à 220 °C.",
        "Dorer les saucisses dans l'huile, directement dans un plat à four, 10 minutes au four, jusqu'à ce que l'huile soit fumante.",
        "Verser vivement la pâte autour des saucisses et cuire 25 minutes sans ouvrir, jusqu'à ce qu'elle soit gonflée et bien dorée.",
        "Pendant ce temps, faire fondre les oignons émincés dans le beurre, 15 minutes, jusqu'à ce qu'ils soient bruns, puis ajouter l'eau, le bouillon et la moutarde, et lier avec la fécule délayée ; cuire les haricots verts 8 minutes.",
        "Servir aussitôt avec la sauce et les haricots."],
       rest=30,
       storage="Meilleur tout juste fait ; la pâte retombe en refroidissant.")

recipe("ragout-boeuf-biere-brune-puree", "Ragoût de bœuf à la bière brune, carottes et purée",
       "Le ragoût des pubs irlandais et anglais en hiver : du bœuf saisi puis mijoté très longuement dans la bière brune avec des carottes, des oignons, du thym et du laurier, jusqu'à ce que la sauce soit sombre et un peu amère. Avec une purée.",
       4, 25, 150, ["plat", "mijote", "monde", "batch-cooking"],
       ["boeuf-paleron 800 g | en gros cubes", "biere 330 ml | brune", "farine 30 g", "oignon 2 piece", "carotte 3 piece", "ail 2 piece", "concentre-tomate 20 g",
        "thym 2 g", "laurier 2 piece", "sucre-roux 10 g", "huile-tournesol 2 tbsp", "eau 200 ml", "pomme-de-terre 900 g", "beurre 30 g", "lait 120 ml"],
       ["Fariner le bœuf et le dorer dans l'huile en deux fois, 10 minutes, puis le réserver.",
        "Faire revenir les oignons émincés et l'ail, 6 minutes, puis le concentré, 1 minute.",
        "Remettre le bœuf avec la bière, l'eau, le sucre, le thym, le laurier et les carottes en gros tronçons, couvrir et mijoter 2 heures 15 à feu doux, jusqu'à ce que la viande se défasse.",
        "Cuire les pommes de terre 20 minutes à l'eau salée et les écraser avec le beurre et le lait chaud.",
        "Servir le ragoût avec la purée."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("cornish-pasty-boeuf-pommes-de-terre-navet", "Cornish pasty, chaussons de Cornouailles au bœuf, pommes de terre et navet",
       "Le chausson des mineurs de Cornouailles, qu'on tenait par le bord épais : une pâte brisée refermée en demi-lune sur des dés de bœuf cru, de pomme de terre, de navet et d'oignon, simplement poivrés, qui cuisent ensemble dans leur jus. Avec une salade.",
       4, 35, 50, ["plat", "four", "monde", "lunch-box"],
       ["pate-brisee 2 piece", "boeuf-rumsteck 450 g | en petits dés", "pomme-de-terre 300 g", "navet 200 g", "oignon 1 piece", "poivre 2 g", "beurre 20 g",
        "oeuf 1 piece", "salade 1 piece"],
       ["Préchauffer le four à 190 °C ; couper les pommes de terre et le navet en fines lamelles et hacher l'oignon.",
        "Découper deux grands disques dans chaque pâte.",
        "Disposer sur une moitié de chaque disque des couches de légumes et de bœuf en salant et en poivrant bien, et poser une noisette de beurre.",
        "Replier la pâte, souder le bord en le torsadant, dorer à l'œuf battu et piquer le dessus.",
        "Cuire 50 minutes, jusqu'à ce que les chaussons soient bien dorés, et servir tièdes avec la salade."],
       storage="Se gardent 3 jours au réfrigérateur et 2 mois au congélateur ; se mangent aussi froids.")

recipe("kedgeree-riz-cabillaud-fume-oeufs-curry", "Kedgeree, riz au curry, poisson et œufs durs",
       "Le plat anglo-indien des petits-déjeuners victoriens, devenu un repas complet : du riz basmati au curry doux et au beurre, mêlé de poisson poché en flocons, de saumon fumé, d'œufs durs et de persil, relevé de citron. Le cabillaud et le saumon fumé remplacent le haddock fumé.",
       4, 20, 30, ["plat", "monde"],
       ["riz-basmati 280 g", "cabillaud 400 g", "saumon-fume 100 g", "oeuf 4 piece", "lait 300 ml", "oignon 1 piece", "curry 6 g", "curcuma 1 g", "beurre 40 g",
        "persil 15 g", "jus-citron 2 tbsp", "laurier 1 piece"],
       ["Pocher le cabillaud dans le lait avec le laurier, 8 minutes à frémissement, puis l'effeuiller en gros flocons.",
        "Cuire les œufs 9 minutes, les refroidir, les écaler et les couper en quartiers.",
        "Faire fondre l'oignon haché dans le beurre, 6 minutes, puis le curry et le curcuma, 1 minute, et le riz rincé.",
        "Couvrir d'eau salée et cuire 12 minutes à couvert, jusqu'à ce que le riz soit tendre, puis y mélanger délicatement le poisson, le saumon fumé en lanières et le jus de citron.",
        "Garnir d'œufs et de persil et servir chaud."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("lancashire-hotpot-agneau-pommes-de-terre", "Lancashire hotpot, agneau et oignons sous des pommes de terre croustillantes",
       "Le plat des ouvriers du nord de l'Angleterre, mis au four le matin et repris le soir : des morceaux d'agneau et d'oignon cuits lentement dans un bouillon au thym, sous un toit de rondelles de pommes de terre qui deviennent croustillantes et dorées. Avec du chou rouge.",
       4, 25, 150, ["plat", "four", "monde"],
       ["agneau-collier 900 g | en morceaux", "oignon 3 piece", "carotte 2 piece", "pomme-de-terre 900 g", "farine 20 g", "thym 2 g", "laurier 2 piece",
        "bouillon-boeuf 1 piece", "eau 500 ml", "beurre 30 g", "chou-rouge 400 g", "vinaigre 2 tbsp"],
       ["Préchauffer le four à 160 °C ; fariner l'agneau et le dorer dans une partie du beurre, 8 minutes.",
        "Disposer l'agneau dans une cocotte avec les oignons et les carottes émincés, le thym et le laurier, et verser l'eau et le bouillon.",
        "Couvrir de rondelles fines de pommes de terre qui se chevauchent et les badigeonner du reste de beurre fondu.",
        "Cuire 2 heures à couvert, puis 30 minutes à découvert à 200 °C, jusqu'à ce que les pommes de terre soient croustillantes et dorées.",
        "Cuire le chou rouge émincé avec le vinaigre et un peu d'eau, 20 minutes, et le servir avec le hotpot."],
       storage="Se garde 4 jours au réfrigérateur.")

recipe("fish-pie-cabillaud-saumon-crevettes-puree", "Fish pie, gratin anglais de poissons et crevettes sous la purée",
       "Le gratin de poisson des familles britanniques : du cabillaud, du saumon et des crevettes dans une sauce blanche au lait, à la moutarde et au persil, avec des épinards, sous une purée de pommes de terre dorée au four.",
       4, 30, 45, ["plat", "four", "monde"],
       ["cabillaud 350 g", "saumon 250 g", "crevette 150 g | décortiquées", "epinard 200 g", "lait 500 ml", "beurre 50 g", "farine 35 g", "moutarde 1 tbsp",
        "persil 15 g", "pomme-de-terre 900 g", "cheddar 40 g | râpé"],
       ["Pocher le cabillaud et le saumon dans le lait, 6 minutes, puis les retirer en gros morceaux et garder le lait.",
        "Faire fondre la plus grande partie du beurre, ajouter la farine, puis le lait de cuisson en fouettant, et cuire 5 minutes ; ajouter la moutarde et le persil.",
        "Cuire les pommes de terre 20 minutes à l'eau salée et les écraser avec le reste de beurre et un peu d'eau de cuisson ; préchauffer le four à 200 °C.",
        "Répartir les épinards crus, le poisson et les crevettes dans un plat, napper de sauce, couvrir de purée et parsemer de cheddar.",
        "Cuire 25 minutes, jusqu'à ce que la sauce bouillonne sur les bords et que la purée soit dorée."],
       storage="Se garde 2 jours au réfrigérateur et 2 mois au congélateur.")

recipe("scotch-eggs-four-salade-moutarde", "Scotch eggs au four, œufs enrobés de chair à saucisse, salade à la moutarde",
       "Le pique-nique anglais par excellence : des œufs mollets enveloppés de chair à saucisse aux herbes, roulés dans la chapelure et dorés au four plutôt que frits, servis avec une salade de pommes de terre et de cornichons à la moutarde.",
       4, 35, 30, ["plat", "four", "monde", "lunch-box"],
       ["oeuf 7 piece | dont 1 pour la panure", "saucisse 4 piece | la chair", "persil 10 g", "thym 1 g", "pain 80 g | rassis, en chapelure", "farine 30 g",
        "huile-tournesol 2 tbsp", "pomme-de-terre 500 g", "cornichon 40 g", "moutarde 2 tbsp", "yaourt 1 piece", "salade 1 piece"],
       ["Cuire six œufs 6 minutes, les plonger dans l'eau glacée et les écaler délicatement ; cuire les pommes de terre 20 minutes à l'eau salée.",
        "Mélanger la chair à saucisse avec le persil et le thym hachés, la diviser en six et aplatir chaque part dans la main.",
        "Envelopper chaque œuf de farce, puis le rouler dans la farine, l'œuf battu et la chapelure ; préchauffer le four à 200 °C.",
        "Poser les œufs sur une plaque, les arroser d'huile et cuire 25 minutes, jusqu'à ce qu'ils soient dorés.",
        "Couper les pommes de terre et les mélanger aux cornichons, à la moutarde et au yaourt, et servir avec les œufs coupés en deux et la salade."],
       storage="Se gardent 2 jours au réfrigérateur ; se mangent froids.")

recipe("cock-a-leekie-soupe-poulet-poireaux", "Cock-a-leekie, soupe écossaise au poulet, aux poireaux et au riz",
       "La soupe nationale de l'Écosse, servie pour la nuit de Burns : du poulet cuit doucement avec des poireaux en quantité, des carottes et du thym, avec du riz pour l'épaissir, puis effiloché dans son bouillon. Le riz remplace l'orge perlé.",
       4, 20, 75, ["soupe", "plat", "mijote", "monde"],
       ["poulet-cuisse 4 piece", "poireau 4 piece", "carotte 2 piece", "celeri-branche 100 g", "riz 100 g", "thym 2 g", "laurier 2 piece", "eau 2000 ml",
        "bouillon-volaille 1 piece", "persil 15 g", "pain 200 g"],
       ["Cuire les cuisses dans l'eau avec le bouillon, le vert des poireaux, le thym et le laurier, 45 minutes à frémissement, en écumant.",
        "Retirer le poulet, filtrer le bouillon et effilocher la chair en jetant la peau et les os.",
        "Remettre le bouillon à cuire avec le blanc des poireaux en rondelles, les carottes et le céleri en dés et le riz, 20 minutes.",
        "Ajouter le poulet et cuire 5 minutes.",
        "Parsemer de persil et servir avec le pain."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

# --- États-Unis et Canada ---------------------------------------------------------------------

recipe("pulled-pork-barbecue-coleslaw-buns", "Pulled pork, porc effiloché au barbecue, coleslaw et petits pains",
       "Le porc des barbecues du sud des États-Unis : une épaule frottée d'épices et de sucre roux, cuite très lentement au four jusqu'à ce qu'elle s'effiloche à la fourchette, mêlée d'une sauce barbecue maison et servie dans des petits pains avec un coleslaw croquant.",
       6, 25, 240, ["plat", "four", "monde", "batch-cooking"],
       ["porc-epaule 1200 g | en un morceau", "paprika 8 g", "sucre-roux 50 g | dont 25 g pour la sauce", "cumin 2 g", "ail 3 piece", "ketchup 150 g", "vinaigre 4 tbsp",
        "moutarde 1 tbsp", "eau 200 ml", "pain 480 g | 6 petits pains ronds", "chou-vert 400 g", "carotte 2 piece", "mayonnaise 80 g"],
       ["Frotter le porc avec le paprika, la moitié du sucre roux, le cumin, l'ail pilé et du sel, et le laisser 1 heure au frais.",
        "Le cuire dans une cocotte couverte avec l'eau, 4 heures au four à 150 °C, jusqu'à ce qu'il se défasse à la fourchette.",
        "Faire réduire le jus de cuisson avec le ketchup, le vinaigre, la moutarde et le reste du sucre, 8 minutes, jusqu'à une sauce épaisse.",
        "Émincer finement le chou, râper les carottes et les mélanger à la mayonnaise et à un trait de vinaigre.",
        "Effilocher le porc, le mêler à la sauce et le servir dans les petits pains avec le coleslaw."],
       rest=60,
       storage="Le porc se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("chowder-poisson-mais-lardons", "Chowder de la Nouvelle-Angleterre au poisson, au maïs et aux lardons",
       "La soupe épaisse des ports du Maine et du Massachusetts : des lardons fondus, de l'oignon, du céleri et des pommes de terre cuits dans le lait, avec du maïs et des morceaux de cabillaud qui se défont, et quelques moules pour rappeler les palourdes d'origine. Avec du pain.",
       4, 20, 35, ["soupe", "plat", "mijote", "monde"],
       ["cabillaud 500 g", "moule 500 g", "lardon 120 g", "pomme-de-terre 500 g", "oignon 1 piece", "celeri-branche 100 g", "mais 200 g", "farine 25 g",
        "lait 800 ml", "eau 200 ml", "thym 1 g", "persil 15 g", "pain 200 g"],
       ["Ouvrir les moules dans l'eau à couvert, 4 minutes, les décortiquer et filtrer le jus.",
        "Faire fondre les lardons, 5 minutes, puis l'oignon et le céleri en dés, 5 minutes, et la farine, 1 minute.",
        "Ajouter le lait, le jus des moules, les pommes de terre en dés et le thym, et cuire 15 minutes à feu doux, jusqu'à ce qu'elles soient tendres.",
        "Ajouter le cabillaud en morceaux et le maïs, et cuire 6 minutes, puis les moules, 1 minute.",
        "Parsemer de persil et servir avec le pain."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer doucement.")

recipe("gumbo-poulet-saucisse-fumee-gombos", "Gumbo de Louisiane au poulet, à la saucisse fumée et aux gombos",
       "Le ragoût créole de La Nouvelle-Orléans, qui commence par un roux cuit patiemment jusqu'à la couleur du chocolat : du poulet, de la saucisse fumée, la « sainte trinité » oignon-céleri-poivron et des gombos qui épaississent la sauce. La saucisse fumée remplace l'andouille. Avec du riz.",
       4, 25, 75, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 600 g | désossés", "saucisse-fumee 1 piece", "gombo 250 g", "oignon 1 piece", "celeri-branche 150 g", "poivron 1 piece", "ail 3 piece",
        "farine 45 g", "huile-tournesol 3 tbsp", "tomate-concassee 200 g", "paprika 4 g", "piment 2 g", "thym 1 g", "laurier 2 piece", "bouillon-volaille 1 piece",
        "eau 1000 ml", "riz 200 g"],
       ["Cuire la farine dans l'huile à feu moyen-doux, 20 minutes, en remuant sans cesse, jusqu'à un roux brun foncé.",
        "Ajouter l'oignon, le céleri et le poivron en dés et l'ail, et cuire 8 minutes, jusqu'à ce qu'ils soient tendres.",
        "Verser l'eau chaude petit à petit en fouettant, puis le bouillon, la tomate, les épices, le thym et le laurier.",
        "Ajouter le poulet en morceaux, la saucisse en rondelles et les gombos en tronçons, et mijoter 40 minutes, jusqu'à ce que la sauce soit épaisse ; cuire le riz.",
        "Servir le gumbo sur le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

recipe("meatloaf-boeuf-glace-ketchup-puree", "Meatloaf, pain de viande glacé au ketchup, purée et haricots verts",
       "Le pain de viande des dîners familiaux américains : du bœuf haché mêlé d'oignon, de mie de pain, d'œuf et de moutarde, moulé en pain et glacé au four d'un mélange de ketchup et de sucre roux qui caramélise. Avec une purée et des haricots verts.",
       6, 25, 60, ["plat", "four", "monde", "batch-cooking"],
       ["boeuf-hache 800 g", "oignon 1 piece", "pain-de-mie 80 g", "lait 80 ml", "oeuf 2 piece", "moutarde 1 tbsp", "thym 1 g", "ketchup 100 g", "sucre-roux 20 g",
        "vinaigre 1 tbsp", "pomme-de-terre 1000 g", "beurre 30 g", "haricot-vert 500 g"],
       ["Préchauffer le four à 180 °C ; tremper la mie de pain dans le lait et faire fondre l'oignon haché dans un peu de beurre, 5 minutes.",
        "Mélanger le bœuf avec la mie, l'oignon, les œufs, la moutarde, le thym, du sel et du poivre, sans trop travailler.",
        "Façonner un pain sur une plaque, le napper du ketchup mélangé au sucre et au vinaigre, et cuire 55 minutes, jusqu'à ce que le glaçage soit caramélisé et le cœur cuit.",
        "Cuire les pommes de terre 20 minutes et les écraser avec le reste du beurre ; cuire les haricots verts 8 minutes.",
        "Laisser reposer le pain 10 minutes, le trancher et servir avec la purée et les haricots."],
       storage="Se garde 4 jours au réfrigérateur ; froid, il se tranche pour les sandwichs.")

recipe("chicken-pot-pie-poulet-legumes-feuilletee", "Chicken pot pie, tourte au poulet et aux légumes sous la pâte feuilletée",
       "La tourte réconfortante des soirs d'hiver américains : des morceaux de poulet, des carottes, du céleri, des champignons et des petits pois dans une sauce crémeuse au thym, sous un couvercle de pâte feuilletée dorée.",
       4, 25, 45, ["plat", "four", "monde"],
       ["poulet-filet 600 g", "pate-feuilletee 1 piece", "carotte 2 piece", "celeri-branche 100 g", "oignon 1 piece", "champignon 200 g", "petits-pois-carottes 150 g",
        "beurre 30 g", "farine 35 g", "lait 400 ml", "bouillon-volaille 1 piece", "creme 80 ml", "thym 1 g", "oeuf 1 piece", "salade 1 piece"],
       ["Faire revenir l'oignon, les carottes, le céleri et les champignons en dés dans le beurre, 8 minutes, puis le poulet en morceaux, 5 minutes.",
        "Ajouter la farine, 1 minute, puis le lait, le bouillon émietté et le thym, et cuire 6 minutes en remuant, jusqu'à une sauce épaisse ; ajouter la crème et les petits pois.",
        "Préchauffer le four à 200 °C ; verser la garniture dans un plat et la laisser tiédir 10 minutes.",
        "Couvrir de la pâte, souder les bords, la dorer à l'œuf battu et y faire une cheminée.",
        "Cuire 25 minutes, jusqu'à ce que la pâte soit gonflée et bien dorée, et servir avec la salade."],
       storage="Se garde 3 jours au réfrigérateur ; la pâte se recroustille au four.")

recipe("poulet-babeurre-four-mais-coleslaw", "Poulet croustillant mariné au yaourt, épis de maïs et coleslaw",
       "Le poulet frit des tables du Sud, version au four : des hauts de cuisse marinés dans le yaourt salé et le paprika, qui les rend tendres, puis enrobés de farine épicée et dorés au four, avec du maïs grillé au beurre et un coleslaw. Le yaourt remplace le babeurre.",
       4, 25, 40, ["plat", "four", "monde"],
       ["poulet-haut-cuisse 800 g", "yaourt 2 piece", "paprika 6 g", "ail 2 piece", "farine 100 g", "piment 1 g", "huile-tournesol 4 tbsp", "mais 400 g",
        "beurre 20 g", "chou-vert 300 g", "carotte 1 piece", "mayonnaise 60 g", "vinaigre 1 tbsp"],
       ["Mariner le poulet dans le yaourt avec la moitié du paprika, l'ail pilé et du sel, au moins 2 heures au frais.",
        "Préchauffer le four à 210 °C ; mélanger la farine avec le reste de paprika, le piment et du sel, et y rouler le poulet égoutté.",
        "Poser le poulet sur une plaque huilée, l'arroser du reste d'huile et cuire 35 à 40 minutes en le retournant, jusqu'à ce qu'il soit doré, croustillant et cuit à cœur.",
        "Émincer le chou, râper la carotte et mélanger avec la mayonnaise et le vinaigre ; faire griller le maïs au beurre à la poêle, 6 minutes.",
        "Servir le poulet avec le maïs et le coleslaw."],
       rest=120,
       storage="Se garde 2 jours au réfrigérateur ; se recroustille au four.")

recipe("philly-cheesesteak-boeuf-poivrons-fromage", "Philly cheesesteak, sandwich au bœuf émincé, oignons, poivrons et fromage fondu",
       "Le sandwich de Philadelphie, qu'on commande « wit » ou « witout » oignons : du bœuf tranché très finement, saisi sur la plaque avec des oignons et des poivrons fondants, couvert de fromage qui fond dans la chaleur et glissé dans un long pain. La mozzarella et le cheddar remplacent le provolone.",
       4, 20, 20, ["plat", "poele", "monde"],
       ["boeuf-entrecote 600 g", "oignon 2 piece", "poivron 2 piece", "champignon 150 g", "mozzarella 100 g", "cheddar 40 g", "pain 320 g | 4 pains longs",
        "huile-tournesol 2 tbsp", "salade 1 piece"],
       ["Mettre le bœuf 20 minutes au congélateur, puis le trancher aussi finement que possible.",
        "Faire fondre les oignons et les poivrons émincés et les champignons dans la moitié de l'huile, 12 minutes, jusqu'à ce qu'ils soient dorés.",
        "Saisir le bœuf dans le reste d'huile très chaude, 2 minutes, en le hachant à la spatule, et le mêler aux légumes.",
        "Répartir en quatre tas dans la poêle, couvrir de fromage et laisser fondre 1 minute à couvert.",
        "Ouvrir les pains, y glisser chaque tas à la spatule et servir avec la salade."],
       rest=20,
       storage="Meilleur tout juste fait.")

recipe("tourtiere-quebecoise-porc-boeuf-epices", "Tourtière québécoise au porc et au bœuf épicés",
       "La tourte des réveillons du Québec : une farce de porc et de bœuf hachés cuits avec de l'oignon, de la pomme de terre râpée, de la cannelle, de la muscade et du clou de girofle, entre deux pâtes brisées dorées. La muscade remplace le clou de girofle. Avec une salade et des cornichons.",
       6, 30, 60, ["plat", "four", "monde", "batch-cooking"],
       ["pate-brisee 2 piece", "porc 400 g | haché", "boeuf-hache 400 g", "oignon 1 piece", "pomme-de-terre 250 g", "ail 2 piece", "cannelle 2 g", "muscade 1 g",
        "thym 1 g", "eau 200 ml", "oeuf 1 piece", "salade 1 piece", "cornichon 80 g"],
       ["Cuire le porc, le bœuf, l'oignon haché, l'ail et les épices avec l'eau, 20 minutes à feu doux, en émiettant, jusqu'à ce que presque tout le liquide se soit évaporé.",
        "Râper la pomme de terre, l'ajouter et cuire 10 minutes, jusqu'à ce que la farce se tienne, puis la laisser tiédir ; préchauffer le four à 200 °C.",
        "Foncer un moule d'une pâte, garnir de farce, couvrir de l'autre pâte et souder les bords.",
        "Dorer à l'œuf battu, faire une cheminée et cuire 30 minutes, jusqu'à ce que la pâte soit bien dorée.",
        "Laisser reposer 10 minutes et servir avec la salade et les cornichons."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("pate-chinois-boeuf-mais-puree", "Pâté chinois québécois, bœuf haché, maïs et purée",
       "Le plat des cantines et des familles du Québec, malgré son nom : un étage de bœuf haché aux oignons, un étage de maïs en grains et un étage de purée de pommes de terre, gratiné au four. Avec du ketchup, comme là-bas.",
       4, 20, 45, ["plat", "four", "monde", "economique"],
       ["boeuf-hache 600 g", "oignon 2 piece", "mais 400 g", "pomme-de-terre 1000 g", "beurre 30 g", "lait 150 ml", "paprika 2 g", "huile-tournesol 1 tbsp",
        "ketchup 60 g", "salade 1 piece"],
       ["Cuire les pommes de terre 20 minutes à l'eau salée et les écraser avec le beurre et le lait chaud.",
        "Faire dorer le bœuf et les oignons hachés dans l'huile, 10 minutes, en émiettant, et assaisonner ; préchauffer le four à 190 °C.",
        "Étaler le bœuf dans un plat, couvrir de maïs égoutté, puis de purée.",
        "Saupoudrer de paprika et cuire 25 minutes, jusqu'à ce que le dessus soit doré.",
        "Servir avec le ketchup et la salade."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("cobb-salad-poulet-lardons-oeuf-avocat", "Cobb salad, salade composée au poulet, lardons, œuf, avocat et cheddar",
       "La salade inventée au Brown Derby d'Hollywood dans les années 1930 : des rangées bien alignées de poulet grillé, de lardons croustillants, d'œufs durs, d'avocat, de tomates et de fromage sur un lit de salade, avec une vinaigrette à la moutarde. Le cheddar remplace le roquefort.",
       4, 25, 20, ["plat", "salade", "monde", "lunch-box"],
       ["poulet-filet 500 g", "lardon 120 g", "oeuf 4 piece", "avocat 2 piece", "tomate 3 piece", "cheddar 60 g", "salade 2 piece", "ciboulette 10 g",
        "huile-olive 4 tbsp", "vinaigre 2 tbsp", "moutarde 1 tbsp", "pain 150 g"],
       ["Griller le poulet assaisonné à la poêle, 5 minutes de chaque côté, jusqu'à ce qu'il soit cuit à cœur, puis le couper en dés.",
        "Faire dorer les lardons à sec, 6 minutes, et cuire les œufs 9 minutes, puis les écaler et les couper.",
        "Fouetter l'huile, le vinaigre, la moutarde, du sel et du poivre.",
        "Disposer la salade dans un grand plat et poser en rangées le poulet, les lardons, les œufs, l'avocat et les tomates en dés et le cheddar en petits cubes.",
        "Parsemer de ciboulette, arroser de vinaigrette à table et servir avec le pain."],
       storage="Les éléments se gardent 2 jours à part ; l'avocat se coupe au moment.")

recipe("shrimp-and-grits-crevettes-semoule-mais", "Shrimp and grits, crevettes aux lardons sur bouillie de maïs au cheddar",
       "Le plat de la côte de Caroline du Sud, passé du petit-déjeuner des pêcheurs aux tables des restaurants : une bouillie de maïs crémeuse au cheddar, couverte de crevettes sautées avec des lardons, de l'ail, du poivron et un trait de citron. La farine de maïs remplace les grits.",
       4, 15, 30, ["plat", "poele", "monde"],
       ["farine-mais 200 g", "lait 500 ml", "eau 500 ml", "cheddar 80 g | râpé", "beurre 20 g", "crevette 500 g | décortiquées", "lardon 100 g", "poivron 1 piece",
        "ail 3 piece", "paprika 3 g", "jus-citron 2 tbsp", "ciboulette 10 g", "haricot-vert 300 g"],
       ["Porter le lait et l'eau salés à frémissement et y verser la farine de maïs en pluie en fouettant.",
        "Cuire 20 minutes à feu doux en remuant souvent, jusqu'à une bouillie épaisse et lisse, puis ajouter le cheddar et le beurre.",
        "Faire dorer les lardons, 5 minutes, puis le poivron en dés, 4 minutes ; cuire les haricots verts 8 minutes.",
        "Ajouter l'ail, le paprika et les crevettes, et cuire 3 minutes, jusqu'à ce qu'elles soient roses, puis le jus de citron.",
        "Servir les crevettes sur la bouillie, parsemées de ciboulette, avec les haricots."],
       storage="Meilleur tout juste fait ; la bouillie durcit au froid.")

recipe("chicken-and-dumplings-poulet-quenelles", "Chicken and dumplings, ragoût de poulet aux quenelles moelleuses",
       "Le réconfort des grands-mères du sud des États-Unis : du poulet cuit dans un bouillon crémeux avec des carottes, du céleri et du thym, sur lequel on dépose des cuillerées de pâte qui gonflent à la vapeur en quenelles légères.",
       4, 20, 55, ["plat", "mijote", "monde"],
       ["poulet-cuisse 4 piece", "carotte 3 piece", "celeri-branche 150 g", "oignon 1 piece", "thym 2 g", "laurier 1 piece", "eau 1200 ml", "bouillon-volaille 1 piece",
        "farine 220 g | dont 20 g pour la sauce", "levure-chimique 8 g", "lait 160 ml", "beurre 40 g", "persil 15 g"],
       ["Cuire les cuisses dans l'eau avec le bouillon, l'oignon, le thym et le laurier, 35 minutes, puis les effilocher en jetant la peau et les os.",
        "Remettre le bouillon à frémir avec les carottes et le céleri en rondelles, 10 minutes, puis le poulet, et lier avec un peu de farine délayée dans de l'eau froide.",
        "Mélanger le reste de farine, la levure, du sel, le persil haché, le beurre fondu et le lait, sans trop travailler, jusqu'à une pâte collante.",
        "Déposer la pâte par cuillerées sur le ragoût frémissant, couvrir et cuire 15 minutes sans ouvrir, jusqu'à ce que les quenelles soient gonflées et cuites à cœur.",
        "Servir aussitôt."],
       storage="Se garde 2 jours au réfrigérateur ; les quenelles s'alourdissent en refroidissant.")

recipe("saumon-erable-pommes-de-terre-haricots", "Saumon glacé au sirop d'érable, pommes de terre rôties et haricots verts",
       "Le saumon des tables canadiennes, laqué d'un glaçage au sirop d'érable, à la moutarde et à la sauce soja qui caramélise au four, avec des petites pommes de terre rôties au thym et des haricots verts.",
       4, 15, 35, ["plat", "four", "monde"],
       ["saumon 600 g | en pavés", "sirop-erable 4 tbsp", "moutarde 1 tbsp", "sauce-soja 2 tbsp", "ail 1 piece", "pomme-de-terre-grenaille 800 g", "thym 2 g",
        "huile-olive 3 tbsp", "haricot-vert 400 g", "citron 1 piece"],
       ["Préchauffer le four à 200 °C ; enrober les pommes de terre coupées en deux d'huile, de thym et de sel, et les rôtir 35 minutes.",
        "Mélanger le sirop d'érable, la moutarde, la sauce soja et l'ail pilé.",
        "Poser le saumon sur une plaque, le badigeonner de glaçage et l'enfourner pour les 12 dernières minutes, en le badigeonnant une seconde fois à mi-cuisson, jusqu'à ce qu'il soit laqué et nacré.",
        "Cuire les haricots verts 8 minutes à l'eau salée.",
        "Servir le saumon avec les pommes de terre, les haricots et le citron."],
       storage="Se garde 2 jours au réfrigérateur.")

# --- Petit-déjeuner et desserts ---------------------------------------------------------------

recipe("full-english-breakfast-saucisses-oeufs-haricots", "Full English breakfast, saucisses, œufs, haricots, champignons et tomates",
       "Le grand petit-déjeuner anglais des matins de week-end et des cafés de bord de route : des saucisses et des lardons grillés, des œufs au plat, des haricots blancs à la sauce tomate, des champignons et des tomates poêlés, et du pain grillé au beurre. Sans boudin noir, absent du catalogue.",
       4, 15, 25, ["petit-dejeuner", "sale", "poele", "monde"],
       ["saucisse 4 piece", "lardon 120 g", "oeuf 4 piece", "haricot-blanc 400 g | égouttés", "tomate-concassee 200 g", "sucre 5 g", "champignon 250 g",
        "tomate 2 piece", "pain 200 g", "beurre 20 g", "huile-tournesol 1 tbsp"],
       ["Cuire les haricots avec la tomate concassée, le sucre et du sel, 10 minutes à feu doux, jusqu'à une sauce épaisse.",
        "Dorer les saucisses dans l'huile, 12 minutes, en les tournant, puis les lardons, 4 minutes, et les garder au chaud.",
        "Dans la même poêle, faire sauter les champignons émincés, 5 minutes, et les tomates coupées en deux, 3 minutes côté chair.",
        "Cuire les œufs au plat, 3 minutes, et griller le pain.",
        "Servir le tout ensemble sur de grandes assiettes, avec le pain beurré."],
       storage="Se mange tout de suite ; les haricots se gardent 3 jours au réfrigérateur.")

recipe("sticky-toffee-pudding-dattes-sauce-caramel", "Sticky toffee pudding, gâteau aux dattes et sa sauce caramel",
       "Le dessert le plus aimé des pubs anglais : un gâteau très moelleux aux dattes trempées dans le thé ou l'eau bouillante, servi chaud et noyé d'une sauce caramel au sucre roux, au beurre et à la crème.",
       8, 25, 35, ["dessert", "four", "monde"],
       ["datte 200 g | dénoyautées", "eau 250 ml | bouillante", "levure-chimique 8 g", "beurre 160 g | dont 80 g pour la sauce", "sucre-roux 300 g | dont 150 g pour la sauce",
        "oeuf 2 piece", "farine 180 g", "extrait-vanille 1 tsp", "creme-liquide 20 cl"],
       ["Hacher les dattes, les couvrir d'eau bouillante et les laisser gonfler 15 minutes ; préchauffer le four à 180 °C et beurrer un moule.",
        "Fouetter la moitié du beurre avec la moitié du sucre roux, jusqu'à ce que le mélange soit crémeux, puis ajouter les œufs et la vanille.",
        "Incorporer la farine et la levure, puis les dattes avec leur eau, verser dans le moule et cuire 30 à 35 minutes, jusqu'à ce qu'une lame ressorte sèche.",
        "Faire fondre le reste du beurre et du sucre, puis ajouter la crème et laisser bouillonner 4 minutes, jusqu'à une sauce brillante.",
        "Piquer le gâteau chaud, le napper d'une partie de la sauce et servir en carrés avec le reste."],
       rest=15,
       storage="Se garde 4 jours au réfrigérateur ; réchauffer avec la sauce.")

recipe("apple-pie-americaine-pommes-cannelle", "Apple pie, tourte américaine aux pommes et à la cannelle",
       "La tourte des fêtes et des foires américaines, qu'on sert tiède : des tranches de pommes mêlées de sucre roux, de cannelle, de muscade et d'un peu de jus de citron, cuites entre deux pâtes jusqu'à ce que le jus bouillonne par les fentes.",
       8, 30, 55, ["dessert", "four", "monde"],
       ["pate-brisee 2 piece", "pomme 7 piece", "sucre-roux 90 g", "cannelle 3 g", "muscade 1 g", "jus-citron 1 tbsp", "fecule-mais 20 g", "beurre 20 g",
        "oeuf 1 piece", "sucre 10 g"],
       ["Préchauffer le four à 200 °C ; foncer un moule d'une pâte.",
        "Peler les pommes, les couper en fines tranches et les mélanger au sucre roux, à la cannelle, à la muscade, au jus de citron et à la fécule.",
        "Garnir le moule, parsemer de beurre en noisettes et couvrir de l'autre pâte en soudant les bords.",
        "Dorer à l'œuf battu, saupoudrer de sucre, inciser le dessus et cuire 15 minutes, puis 40 minutes à 180 °C, jusqu'à ce que la pâte soit dorée et que le jus bouillonne.",
        "Laisser tiédir au moins 1 heure avant de couper, pour que le jus prenne."],
       rest=60,
       storage="Se garde 3 jours à température ambiante, couverte.")

recipe("carrot-cake-noix-glacage-fromage-frais", "Carrot cake aux noix et son glaçage au fromage frais",
       "Le gâteau aux carottes des coffee shops américains : une pâte moelleuse et épicée aux carottes râpées, aux noix et à la cannelle, couverte d'un glaçage épais au fromage frais, au beurre et au sucre glace.",
       10, 30, 45, ["dessert", "four", "monde"],
       ["carotte 400 g", "farine 250 g", "sucre-roux 200 g", "oeuf 3 piece", "huile-tournesol 180 ml", "levure-chimique 10 g", "cannelle 4 g", "muscade 1 g",
        "noix 80 g", "fromage-frais 200 g", "beurre 50 g | mou", "sucre-glace 120 g", "extrait-vanille 1 tsp"],
       ["Préchauffer le four à 175 °C et chemiser un moule ; râper finement les carottes.",
        "Fouetter les œufs avec le sucre roux et l'huile, puis incorporer la farine, la levure et les épices, et enfin les carottes et les noix concassées.",
        "Verser dans le moule et cuire 45 minutes, jusqu'à ce qu'une lame ressorte sèche, puis laisser refroidir complètement.",
        "Fouetter le fromage frais avec le beurre, le sucre glace et la vanille, jusqu'à un glaçage lisse et ferme.",
        "Étaler le glaçage sur le gâteau froid et le garder au frais 1 heure avant de couper."],
       rest=60,
       storage="Se garde 4 jours au réfrigérateur.")

recipe("key-lime-pie-citron-vert-lait-concentre", "Key lime pie, tarte au citron vert et au lait concentré",
       "La tarte des Keys de Floride : un fond croustillant au beurre garni d'une crème au citron vert et au lait concentré sucré, qui prend en quelques minutes au four, couverte de crème fouettée. La pâte sablée maison remplace les biscuits Graham.",
       8, 30, 30, ["dessert", "four", "monde"],
       ["farine 180 g", "beurre 100 g | froid", "sucre 40 g", "oeuf 4 piece | dont 1 pour la pâte", "lait-concentre-sucre 400 g", "jus-citron-vert 130 ml",
        "creme-liquide 20 cl", "sucre-glace 20 g"],
       ["Sabler la farine, le sucre et le beurre, ajouter un œuf et rassembler en boule, puis foncer un moule et laisser reposer 30 minutes au frais.",
        "Préchauffer le four à 180 °C, piquer la pâte et la cuire à blanc 15 minutes, jusqu'à ce qu'elle soit blonde.",
        "Fouetter les jaunes des trois œufs restants avec le lait concentré, puis le jus de citron vert, jusqu'à ce que le mélange épaississe.",
        "Verser sur le fond et cuire 12 minutes, jusqu'à ce que la crème soit prise mais tremblotante, puis laisser refroidir et garder 3 heures au frais.",
        "Fouetter la crème avec le sucre glace et l'étaler sur la tarte avant de servir."],
       rest=210,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("eton-mess-fraises-meringue-creme", "Eton mess, fraises, meringue brisée et crème fouettée",
       "Le dessert du match de cricket annuel du collège d'Eton : des fraises macérées, des morceaux de meringue croquante et de la crème fouettée, mélangés à la dernière minute dans un joyeux désordre.",
       6, 20, 90, ["dessert", "four", "monde"],
       ["oeuf 3 piece | les blancs", "sucre 150 g", "fraise 500 g", "sucre-glace 30 g", "creme-liquide 30 cl", "jus-citron 1 tbsp"],
       ["Préchauffer le four à 110 °C ; monter les blancs en neige ferme, puis ajouter le sucre en pluie et fouetter jusqu'à ce que la meringue soit brillante.",
        "Étaler la meringue en petits tas sur une plaque et la cuire 1 heure 30, jusqu'à ce qu'elle soit sèche et se détache, puis la laisser refroidir.",
        "Couper les fraises et les mélanger avec la moitié du sucre glace et le jus de citron, 15 minutes.",
        "Fouetter la crème bien froide avec le reste du sucre glace, jusqu'à ce qu'elle soit souple.",
        "Briser la meringue et mélanger rapidement avec la crème et les fraises dans des verres, et servir aussitôt."],
       storage="Se prépare au moment ; la meringue se garde 1 semaine dans une boîte sèche.")

recipe("pouding-chomeur-sirop-erable", "Pouding chômeur au sirop d'érable",
       "Le dessert québécois de la Grande Dépression, fait avec trois fois rien : une pâte à gâteau toute simple versée sur un sirop d'érable bouillant, qui passe dessous pendant la cuisson et forme une sauce caramélisée au fond du plat. Servi tiède.",
       8, 15, 40, ["dessert", "four", "monde"],
       ["farine 200 g", "sucre 100 g", "beurre 80 g | mou", "oeuf 2 piece", "lait 150 ml", "levure-chimique 8 g", "sirop-erable 25 cl", "creme-liquide 15 cl", "eau 100 ml"],
       ["Préchauffer le four à 180 °C ; porter le sirop d'érable, la crème et l'eau à ébullition, 2 minutes.",
        "Fouetter le beurre avec le sucre, jusqu'à ce qu'il soit crémeux, puis ajouter les œufs un à un.",
        "Incorporer la farine et la levure en alternant avec le lait, jusqu'à une pâte lisse.",
        "Étaler la pâte dans un plat beurré et verser le sirop bouillant par-dessus, sans mélanger.",
        "Cuire 35 à 40 minutes, jusqu'à ce que le gâteau soit doré et que le sirop bouillonne sur les bords, et servir tiède."],
       storage="Se garde 3 jours au réfrigérateur ; réchauffer quelques minutes au four.")
