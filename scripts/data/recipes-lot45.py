# Quarante-cinquième lot de recettes originales — exécuté par scripts/generate-recipes-lot45.py.
# Japon (tag « monde ») : 25 plats, 2 petits-déjeuners et 4 desserts, pour porter la région de 19 à
# 50 recettes (gyudon, oyakodon, karaage, tonkatsu, okonomiyaki, curry, ramen au miso, bentos et
# plats teriyaki existent déjà). Le dashi, le mirin, le vinaigre de riz, le panko, l'udon, le soba
# et les haricots azuki manquent au catalogue : la recette le dit et propose ce qui s'en approche.
# Nouvel ingrédient (Ciqual) : feuilles de nori.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Donburi et plats du quotidien ----------------------------------------------------------------

recipe("katsudon-porc-pane-oeuf-riz", "Katsudon, porc pané à l'œuf sur riz",
       "Le bol des étudiants japonais avant un examen : une escalope de porc panée et frite, mijotée quelques instants dans un bouillon sucré-salé à l'oignon puis nappée d'œuf battu tout juste pris, posée sur du riz. La chapelure remplace le panko et un bouillon sucré le dashi et le mirin.",
       4, 25, 25, ["plat", "poele", "monde"],
       ["porc-cote 4 piece | désossées", "farine 40 g", "oeuf 6 piece", "chapelure 100 g", "huile-tournesol 4 tbsp", "oignon 2 piece",
        "bouillon-volaille 1 piece", "eau 300 ml", "sauce-soja 4 tbsp", "sucre 20 g", "riz-rond 300 g", "ciboulette 10 g"],
       ["Cuire le riz selon le paquet.",
        "Aplatir les côtes, les saler, puis les passer dans la farine, dans deux œufs battus et dans la chapelure ; les frire dans l'huile, 4 minutes de chaque côté, jusqu'à ce qu'elles soient dorées, et les couper en lanières.",
        "Mijoter les oignons émincés dans l'eau avec le bouillon, la sauce soja et le sucre, 6 minutes, jusqu'à ce qu'ils soient tendres.",
        "Poser le porc sur les oignons, verser dessus le reste des œufs à peine battus, couvrir et cuire 2 minutes, jusqu'à ce qu'ils soient tout juste pris.",
        "Glisser sur le riz chaud et parsemer de ciboulette."],
       storage="Meilleur tout juste fait.")

recipe("poulet-nanban-sauce-tartare-riz", "Poulet nanban, sauce aigre-douce et sauce tartare",
       "Le plat de Miyazaki : des morceaux de poulet enrobés d'œuf et frits, plongés dans une sauce aigre-douce au vinaigre et au soja, puis nappés d'une sauce tartare aux œufs et aux cornichons. Servi avec du riz et du chou.",
       4, 25, 20, ["plat", "poele", "monde"],
       ["poulet-haut-cuisse 600 g", "farine 50 g", "oeuf 4 piece", "huile-tournesol 6 tbsp", "vinaigre 4 tbsp", "sauce-soja 3 tbsp",
        "sucre 30 g", "mayonnaise 100 g", "cornichon 30 g", "oignon-rouge 1 piece", "persil 10 g", "riz-rond 300 g", "chou-vert 200 g"],
       ["Cuire le riz et deux œufs 10 minutes ; hacher les œufs durs avec les cornichons, un peu d'oignon rouge et le persil, et les mélanger à la mayonnaise.",
        "Chauffer le vinaigre, la sauce soja et le sucre jusqu'à ce que le sucre fonde.",
        "Fariner le poulet coupé en gros morceaux, le tremper dans les deux autres œufs battus et le frire dans l'huile, 6 minutes, jusqu'à ce qu'il soit doré et cuit.",
        "Tremper le poulet chaud dans la sauce aigre-douce.",
        "Servir avec le riz et le chou émincé très finement, nappé de sauce tartare."],
       storage="Le poulet se garde 2 jours au réfrigérateur ; la sauce tartare, 2 jours.")

recipe("shogayaki-porc-gingembre-riz-chou", "Shōgayaki, porc sauté au gingembre",
       "Le classique des cantines japonaises : de fines tranches de porc saisies puis laquées dans une sauce au gingembre râpé, à la sauce soja et au sucre, servies avec du riz, du chou émincé et une soupe miso.",
       4, 15, 15, ["plat", "poele", "monde", "economique", "express"],
       ["porc-epaule 500 g | en tranches très fines", "gingembre 30 g", "ail 1 piece", "sauce-soja 4 tbsp", "sucre 15 g", "oignon 1 piece",
        "huile-tournesol 1 tbsp", "riz-rond 300 g", "chou-vert 250 g", "miso 40 g", "eau 600 ml", "tofu 100 g"],
       ["Cuire le riz ; mélanger le gingembre et l'ail râpés avec la sauce soja et le sucre.",
        "Émincer le chou très finement et le garder au froid.",
        "Saisir le porc et l'oignon émincé dans l'huile à feu vif, 4 minutes, jusqu'à ce qu'ils soient dorés.",
        "Verser la sauce et cuire 2 minutes, jusqu'à ce qu'elle laque la viande ; chauffer l'eau, y délayer le miso hors du feu et ajouter le tofu en dés.",
        "Servir le porc avec le riz, le chou et la soupe miso."],
       storage="Le porc se garde 2 jours au réfrigérateur.")

recipe("nikujaga-boeuf-pommes-de-terre", "Nikujaga, bœuf et pommes de terre mijotés",
       "Le plat « de maman » au Japon : du bœuf en fines tranches, des pommes de terre, des carottes et des oignons mijotés dans un bouillon sucré-salé à la sauce soja jusqu'à ce que les légumes en soient imprégnés. Un bouillon sucré remplace le dashi et le mirin.",
       4, 20, 35, ["plat", "mijote", "monde", "economique"],
       ["boeuf-rumsteck 400 g | en tranches très fines", "pomme-de-terre 700 g", "carotte 2 piece", "oignon 2 piece", "haricot-vert 150 g",
        "bouillon-legumes 1 piece", "eau 500 ml", "sauce-soja 5 tbsp", "sucre 30 g", "huile-tournesol 1 tbsp", "riz-rond 250 g"],
       ["Cuire le riz selon le paquet.",
        "Faire revenir le bœuf dans l'huile, 2 minutes, puis les oignons en quartiers, 2 minutes.",
        "Ajouter les pommes de terre et les carottes en gros morceaux, l'eau, le bouillon émietté, la sauce soja et le sucre.",
        "Couvrir d'un couvercle posé directement sur les légumes et mijoter 25 minutes, jusqu'à ce que les pommes de terre soient tendres et brunies par le jus.",
        "Ajouter les haricots verts coupés en deux, cuire 5 minutes et servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur ; meilleur le lendemain.")

recipe("yakitori-brochettes-poulet-tare-riz", "Yakitori, brochettes de poulet à la sauce tare",
       "Les brochettes des izakaya : des morceaux de haut de cuisse de poulet alternés avec du poireau, grillés et laqués plusieurs fois d'une sauce tare réduite à la sauce soja et au sucre. Servies avec du riz et du concombre.",
       4, 25, 20, ["plat", "four", "monde"],
       ["poulet-haut-cuisse 700 g", "poireau 2 piece", "sauce-soja 6 tbsp", "sucre 40 g", "eau 50 ml", "gingembre 10 g",
        "graine-sesame 5 g", "riz-rond 300 g", "concombre 1 piece", "vinaigre 1 tbsp"],
       ["Cuire le riz ; réduire la sauce soja, le sucre, l'eau et le gingembre 8 minutes, jusqu'à ce que la sauce soit sirupeuse.",
        "Couper le poulet en cubes et le blanc des poireaux en tronçons de 3 cm, et les enfiler en alternance sur des brochettes.",
        "Préchauffer le four en position gril et griller les brochettes 6 minutes de chaque côté.",
        "Badigeonner de sauce et griller encore 2 minutes de chaque côté, deux fois, jusqu'à ce qu'elles soient laquées.",
        "Servir avec le riz, parsemé de sésame, et le concombre en fines rondelles au vinaigre."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("hambagu-steak-hache-sauce-riz", "Hambāgu, steak haché japonais en sauce",
       "Le steak haché de la cuisine yōshoku : une galette tendre de bœuf et de porc à l'oignon et au pain, saisie puis cuite dans une sauce au ketchup, à la sauce soja et au beurre, servie avec du riz, des carottes glacées et des haricots verts.",
       4, 25, 25, ["plat", "poele", "monde"],
       ["boeuf-hache 400 g", "porc 200 g | haché", "oignon 1 piece", "pain-de-mie 40 g", "lait 50 ml", "oeuf 1 piece", "muscade 1 g",
        "ketchup 60 g", "sauce-soja 2 tbsp", "eau 100 ml", "beurre 20 g", "huile-tournesol 1 tbsp", "riz-rond 300 g", "carotte 2 piece",
        "haricot-vert 200 g"],
       ["Faire fondre l'oignon haché dans un peu de beurre, 5 minutes ; tremper le pain dans le lait.",
        "Mélanger les viandes avec l'oignon, le pain, l'œuf, la muscade et du sel, pétrir 2 minutes et former quatre galettes ovales creusées au centre.",
        "Cuire le riz, les carottes en rondelles et les haricots verts.",
        "Saisir les galettes dans l'huile, 3 minutes de chaque côté, puis verser l'eau, couvrir et cuire 8 minutes à feu doux.",
        "Ajouter le ketchup, la sauce soja et le reste du beurre, laisser réduire 2 minutes en nappant les galettes, et servir."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("omurice-riz-poulet-omelette", "Omurice, riz au poulet sous une omelette",
       "L'omelette au riz des cafés japonais : un riz sauté au poulet, à l'oignon et au ketchup, enveloppé d'une omelette baveuse et nappé de ketchup. Le riz de la veille est idéal.",
       4, 15, 20, ["plat", "poele", "monde", "anti-gaspi"],
       ["riz-rond 250 g | cuit la veille", "poulet-filet 300 g | en petits dés", "oignon 1 piece", "petit-pois 100 g | surgelés",
        "ketchup 100 g", "sauce-soja 1 tbsp", "beurre 30 g", "oeuf 8 piece", "lait 4 tbsp", "huile-tournesol 1 tbsp"],
       ["Faire revenir le poulet et l'oignon haché dans l'huile et la moitié du beurre, 6 minutes.",
        "Ajouter les petits pois, le riz, les deux tiers du ketchup et la sauce soja, et sauter 4 minutes, jusqu'à ce que le riz soit bien rouge.",
        "Battre deux œufs avec un peu de lait et du sel, et les cuire dans une poêle beurrée, 1 minute, en remuant pour qu'ils restent baveux.",
        "Poser une portion de riz au centre et replier l'omelette dessus, puis la retourner sur l'assiette ; recommencer.",
        "Napper du reste du ketchup et servir."],
       storage="Le riz au poulet se garde 2 jours au réfrigérateur ; l'omelette, au moment.")

recipe("yakisoba-porc-chou-nouilles", "Yakisoba, nouilles sautées au porc et au chou",
       "Les nouilles des fêtes de quartier au Japon : des nouilles aux œufs sautées avec du porc, du chou, de la carotte et des pousses de soja dans une sauce brune sucrée au ketchup, à la sauce soja et à la sauce d'huître, avec du gingembre et des flocons de nori.",
       4, 15, 15, ["plat", "poele", "monde", "economique", "express"],
       ["nouilles-oeufs 400 g", "porc-poitrine 250 g | en fines tranches", "chou-vert 300 g", "carotte 1 piece", "oignon 1 piece",
        "pousse-soja 150 g", "ketchup 40 g", "sauce-soja 3 tbsp", "sauce-huitre 2 tbsp", "sucre 10 g", "huile-tournesol 2 tbsp",
        "nori 1 piece", "gingembre 15 g"],
       ["Cuire les nouilles selon le paquet, les égoutter et mélanger le ketchup, la sauce soja, la sauce d'huître et le sucre.",
        "Saisir le porc coupé en morceaux dans l'huile, 3 minutes, jusqu'à ce qu'il soit doré.",
        "Ajouter l'oignon, la carotte en julienne et le chou en lanières, et sauter 4 minutes à feu vif.",
        "Ajouter les nouilles, la sauce et les pousses de soja, et sauter 3 minutes, jusqu'à ce que tout soit brillant.",
        "Servir parsemé de nori émietté et de gingembre en fine julienne."],
       storage="Se garde 1 jour au réfrigérateur.")

recipe("ramen-shoyu-poulet-oeuf-marine", "Ramen shōyu au poulet et à l'œuf mariné",
       "Le ramen de Tokyo, au bouillon clair à la sauce soja : un bouillon de poulet au gingembre et à l'ail, des nouilles, du poulet poché tranché, un œuf mollet mariné au soja, du pak-choi, de la ciboulette et une feuille de nori.",
       4, 30, 60, ["soupe", "plat", "mijote", "monde"],
       ["poulet-cuisse 3 piece", "gingembre 30 g", "ail 4 piece", "oignon 1 piece", "eau 2000 ml", "sauce-soja 8 tbsp", "sucre 15 g",
        "oeuf 4 piece", "nouilles-oeufs 400 g", "pak-choi 300 g", "ciboulette 20 g", "nori 2 piece", "huile-sesame 1 tbsp"],
       ["Cuire les œufs 6 minutes 30, les refroidir et les écaler, puis les faire mariner dans la moitié de la sauce soja, le sucre et un peu d'eau, au moins 30 minutes.",
        "Mijoter le poulet avec le gingembre, l'ail, l'oignon et l'eau, 45 minutes, puis retirer le poulet et le trancher.",
        "Assaisonner le bouillon avec le reste de la sauce soja, la marinade des œufs et l'huile de sésame.",
        "Cuire les nouilles selon le paquet et blanchir le pak-choi 2 minutes.",
        "Répartir les nouilles dans les bols, verser le bouillon brûlant et garnir de poulet, d'un demi-œuf, de pak-choi, de ciboulette et d'un morceau de nori."],
       rest=30,
       storage="Le bouillon se garde 4 jours au réfrigérateur et 3 mois au congélateur ; les œufs marinés, 3 jours.")

recipe("teishoku-saumon-grille-riz-miso", "Teishoku au saumon grillé, riz, soupe miso et concombre",
       "Le menu complet des cantines japonaises : un pavé de saumon salé et grillé, du riz, une soupe miso au tofu et à la ciboulette, et un petit concombre mariné au vinaigre et au sésame.",
       4, 20, 20, ["plat", "four", "monde"],
       ["saumon 4 piece | pavés avec la peau", "sel 6 g", "riz-rond 300 g", "miso 50 g", "eau 800 ml", "tofu 150 g", "ciboulette 10 g",
        "concombre 1 piece", "vinaigre 2 tbsp", "sucre 5 g", "graine-sesame 5 g", "jus-citron 1 tbsp"],
       ["Saler le saumon des deux côtés et le laisser reposer 20 minutes ; cuire le riz.",
        "Trancher le concombre très finement, le saler 10 minutes, l'essorer et le mélanger avec le vinaigre, le sucre et le sésame.",
        "Préchauffer le four en position gril, essuyer le saumon et le griller 8 à 10 minutes, peau vers le haut, jusqu'à ce qu'elle soit croustillante.",
        "Chauffer l'eau, y ajouter le tofu en dés, puis délayer le miso hors du feu et parsemer de ciboulette.",
        "Servir sur un plateau le saumon arrosé de citron, le riz, la soupe et le concombre."],
       rest=20,
       storage="Le saumon se garde 2 jours au réfrigérateur ; la soupe, 1 jour.")

recipe("tempura-crevettes-legumes-riz", "Tempura de crevettes et de légumes, riz",
       "La friture légère japonaise : des crevettes, des tranches de patate douce, de courgette et des champignons plongés dans une pâte à l'eau glacée à peine mélangée, frits jusqu'à être croustillants. Servis avec du riz et une sauce soja au gingembre.",
       4, 30, 25, ["plat", "poele", "monde"],
       ["crevette 400 g | décortiquées, avec la queue", "patate-douce 300 g", "courgette 1 piece", "champignon 150 g", "farine 120 g",
        "fecule-mais 30 g", "oeuf 1 piece", "eau 300 ml | dont 200 ml glacée pour la pâte", "huile-tournesol 150 ml", "sauce-soja 4 tbsp",
        "sucre 10 g", "gingembre 15 g", "riz-rond 300 g"],
       ["Cuire le riz ; préparer la sauce avec la sauce soja, l'eau chaude, le sucre et le gingembre râpé.",
        "Couper la patate douce et la courgette en tranches fines et inciser le ventre des crevettes pour qu'elles restent droites.",
        "Chauffer l'huile sur 3 cm dans une casserole jusqu'à ce qu'une goutte de pâte remonte aussitôt en grésillant.",
        "Mélanger l'œuf et l'eau glacée, puis ajouter la farine et la fécule en quelques coups de baguettes seulement, en laissant des grumeaux.",
        "Tremper légumes et crevettes dans la pâte et les frire par petites quantités, 2 à 3 minutes, jusqu'à ce qu'ils soient croustillants et pâles ; égoutter et servir aussitôt avec le riz et la sauce."],
       storage="À manger tout de suite ; ne se garde pas.")

# --- Riz, rouleaux et onigiri ---------------------------------------------------------------------

recipe("onigiri-saumon-thon-mayo-nori", "Onigiri au saumon et au thon-mayonnaise",
       "Les triangles de riz du pique-nique et des boîtes à déjeuner japonaises : du riz rond légèrement salé façonné autour d'une garniture de saumon grillé émietté ou de thon à la mayonnaise, enveloppé d'une bande de nori.",
       4, 30, 20, ["plat", "monde", "lunch-box"],
       ["riz-rond 400 g", "eau 520 ml", "saumon 1 piece | un pavé", "thon-boite 140 g | égoutté", "mayonnaise 40 g", "sauce-soja 1 tbsp",
        "nori 4 piece", "graine-sesame 5 g", "sel 3 g", "concombre 1 piece"],
       ["Rincer le riz jusqu'à ce que l'eau soit claire, puis le cuire dans l'eau 15 minutes à couvert et le laisser reposer 10 minutes.",
        "Griller le saumon salé 10 minutes au four, puis l'émietter ; mélanger le thon avec la mayonnaise et la sauce soja.",
        "Mouiller et saler légèrement les mains, prendre une boule de riz, y creuser un trou, mettre un peu de garniture et refermer.",
        "Façonner en triangle en pressant doucement, puis envelopper la base d'une bande de nori et parsemer de sésame.",
        "Servir avec le concombre en bâtonnets."],
       storage="Se gardent 1 jour au frais, bien emballés ; le nori se pose au moment.")

recipe("makis-saumon-avocat-concombre", "Makis maison au saumon, avocat et concombre",
       "Les rouleaux de riz à faire à la maison : du riz vinaigré étalé sur une feuille de nori, garni de saumon cru très frais ou fumé, d'avocat et de concombre, roulé serré et coupé en tronçons. Servi avec de la sauce soja et du gingembre.",
       4, 50, 20, ["plat", "monde"],
       ["riz-rond 400 g", "eau 520 ml", "vinaigre 5 tbsp", "sucre 25 g", "sel 3 g", "nori 6 piece", "saumon 300 g | très frais, ou fumé",
        "avocat 2 piece", "concombre 1 piece", "sauce-soja 4 tbsp", "gingembre 20 g", "graine-sesame 10 g"],
       ["Cuire le riz rincé dans l'eau, 15 minutes à couvert, laisser reposer 10 minutes et le vinaigrer avec le vinaigre, le sucre et le sel dissous, en éventant jusqu'à ce qu'il soit tiède.",
        "Couper le saumon, l'avocat et le concombre en longs bâtonnets.",
        "Poser une feuille de nori sur une natte ou un film, l'étaler de riz avec les mains mouillées en laissant 2 cm libres en haut, puis aligner la garniture au tiers inférieur.",
        "Rouler serré en s'aidant de la natte et coller le bord avec un peu d'eau ; recommencer.",
        "Couper chaque rouleau en huit avec un couteau mouillé et servir avec la sauce soja, le gingembre en julienne et le sésame."],
       storage="À manger le jour même ; le saumon cru, dans les heures qui suivent.")

recipe("takikomi-gohan-poulet-champignons", "Takikomi gohan, riz cuit au poulet, aux champignons et aux carottes",
       "Le riz de saison japonais, cuit en une fois avec sa garniture : du riz rond, du poulet en dés, des champignons, de la carotte et du bouillon à la sauce soja, qui cuisent ensemble jusqu'à ce que chaque grain soit parfumé. Servi avec une soupe miso et des légumes.",
       4, 20, 35, ["plat", "mijote", "monde", "economique"],
       ["riz-rond 350 g", "poulet-haut-cuisse 350 g | en petits dés", "champignon 200 g", "carotte 2 piece", "gingembre 10 g",
        "bouillon-volaille 1 piece", "eau 450 ml | dont 400 ml pour le riz", "sauce-soja 4 tbsp", "sucre 10 g", "ciboulette 15 g",
        "miso 40 g", "tofu 100 g", "pak-choi 300 g"],
       ["Rincer le riz jusqu'à ce que l'eau soit claire et l'égoutter 15 minutes.",
        "Mélanger le poulet avec un peu de sauce soja ; émincer les champignons, couper la carotte en fine julienne et râper le gingembre.",
        "Mettre le riz dans une cocotte avec l'eau, le bouillon émietté, le reste de la sauce soja et le sucre, puis étaler le poulet et les légumes dessus sans mélanger.",
        "Porter à ébullition, couvrir et cuire 15 minutes à feu très doux, puis laisser reposer 15 minutes sans ouvrir.",
        "Mélanger délicatement, parsemer de ciboulette et servir avec le pak-choi blanchi et une soupe miso au tofu faite avec le reste de l'eau."],
       rest=15,
       storage="Se garde 2 jours au réfrigérateur ; réchauffer avec un peu d'eau.")

# --- Tofu, poisson et fruits de mer ---------------------------------------------------------------

recipe("agedashi-tofu-bouillon-soja", "Agedashi tofu, tofu frit dans un bouillon à la sauce soja",
       "Un classique des izakaya servi ici en plat : des cubes de tofu enrobés de fécule et frits jusqu'à être croustillants dehors et fondants dedans, plongés dans un bouillon chaud à la sauce soja, avec du radis râpé, du gingembre et de la ciboulette.",
       4, 20, 20, ["plat", "poele", "monde"],
       ["tofu 800 g | ferme", "fecule-mais 60 g", "huile-tournesol 6 tbsp", "bouillon-legumes 1 piece", "eau 400 ml", "sauce-soja 4 tbsp",
        "sucre 15 g", "radis 150 g", "gingembre 15 g", "ciboulette 15 g", "riz-rond 300 g", "pak-choi 300 g"],
       ["Égoutter le tofu 15 minutes entre deux torchons, puis le couper en gros cubes ; cuire le riz.",
        "Chauffer l'eau avec le bouillon émietté, la sauce soja et le sucre, sans faire bouillir.",
        "Rouler le tofu dans la fécule et le frire dans l'huile, 2 minutes sur chaque face, jusqu'à ce qu'il soit doré et croustillant.",
        "Blanchir le pak-choi 2 minutes ; râper le radis et le gingembre.",
        "Disposer le tofu dans des bols creux, verser le bouillon autour, garnir de radis, de gingembre et de ciboulette, et servir avec le riz et le pak-choi."],
       storage="À manger tout de suite ; le bouillon se garde 3 jours.")

recipe("ebi-chili-crevettes-sauce-pimentee", "Ebi chili, crevettes sautées à la sauce pimentée",
       "Le plat chūka, la cuisine sino-japonaise : des crevettes saisies puis enrobées d'une sauce brillante au ketchup, au piment, à l'ail, au gingembre et à la ciboulette, liée à la fécule. Servi avec du riz.",
       4, 15, 15, ["plat", "poele", "monde", "express"],
       ["crevette 600 g | décortiquées", "fecule-mais 15 g", "ketchup 80 g", "piment 2 g", "ail 3 piece", "gingembre 15 g",
        "sauce-soja 1 tbsp", "sucre 10 g", "eau 150 ml", "ciboulette 20 g", "huile-tournesol 2 tbsp", "riz-rond 300 g", "pak-choi 300 g"],
       ["Cuire le riz ; enrober les crevettes d'un peu de fécule et de sel.",
        "Saisir les crevettes dans l'huile, 2 minutes, jusqu'à ce qu'elles soient roses, et les réserver.",
        "Faire revenir l'ail, le gingembre et le piment hachés, 1 minute, puis ajouter le ketchup, la sauce soja, le sucre et l'eau.",
        "Lier la sauce avec le reste de fécule délayée, remettre les crevettes et la ciboulette ciselée, et cuire 1 minute, jusqu'à ce que la sauce soit brillante.",
        "Servir avec le riz et le pak-choi blanchi 2 minutes."],
       storage="Se garde 1 jour au réfrigérateur.")

recipe("ikayaki-encornets-grilles-soja-riz", "Ikayaki, encornets grillés à la sauce soja",
       "Les encornets des stands de fête au Japon : des encornets entiers incisés, saisis à feu vif puis laqués d'une sauce soja sucrée au gingembre, servis avec du riz, du concombre et de la mayonnaise.",
       4, 15, 15, ["plat", "poele", "monde", "express"],
       ["encornet 800 g | nettoyés", "sauce-soja 4 tbsp", "sucre 20 g", "gingembre 15 g", "huile-tournesol 2 tbsp", "riz-rond 300 g",
        "concombre 1 piece", "mayonnaise 40 g", "ciboulette 10 g", "jus-citron 1 tbsp"],
       ["Cuire le riz ; inciser les corps des encornets en croisillons sans les traverser.",
        "Mélanger la sauce soja, le sucre et le gingembre râpé.",
        "Saisir les encornets dans l'huile très chaude, 2 minutes de chaque côté, jusqu'à ce qu'ils se recourbent et dorent.",
        "Verser la sauce et laisser réduire 1 minute en les retournant, jusqu'à ce qu'ils soient laqués.",
        "Couper en anneaux et servir avec le riz, le concombre, la mayonnaise au citron et la ciboulette."],
       storage="Meilleur tout juste fait.")

# --- Nouilles, raviolis et yōshoku ----------------------------------------------------------------

recipe("hiyashi-chuka-nouilles-froides", "Hiyashi chūka, nouilles froides garnies",
       "Les nouilles de l'été japonais : des nouilles aux œufs refroidies, garnies de lanières de jambon, d'omelette fine, de concombre et de tomate, arrosées d'une sauce aigre-douce à la sauce soja, au vinaigre et au sésame.",
       4, 25, 15, ["plat", "monde", "salade"],
       ["nouilles-oeufs 400 g", "jambon 4 piece | tranches", "oeuf 4 piece", "concombre 1 piece", "tomate 2 piece", "pousse-soja 150 g",
        "sauce-soja 5 tbsp", "vinaigre 4 tbsp", "sucre 20 g", "huile-sesame 2 tbsp", "eau 50 ml", "graine-sesame 10 g", "huile-tournesol 1 tbsp"],
       ["Mélanger la sauce soja, le vinaigre, le sucre, l'huile de sésame et l'eau, et réfrigérer.",
        "Cuire les nouilles selon le paquet, les rincer longuement à l'eau froide et les égoutter ; blanchir les pousses de soja 1 minute.",
        "Battre les œufs, cuire deux omelettes fines dans l'huile, 1 minute chacune, puis les rouler et les couper en lanières.",
        "Couper le jambon et le concombre en julienne et la tomate en quartiers.",
        "Disposer les nouilles dans des assiettes creuses, garnir en rayons, arroser de sauce froide et parsemer de sésame."],
       storage="Se garde 1 jour au réfrigérateur, la sauce à part.")

recipe("gyoza-porc-chou-poeles", "Gyōza, raviolis au porc et au chou grillés-vapeur",
       "Les raviolis japonais grillés d'un côté et cuits à la vapeur de l'autre : une pâte maison très fine garnie de porc haché, de chou, d'ail, de gingembre et de ciboulette, servie avec une sauce soja au vinaigre et du riz.",
       4, 60, 25, ["plat", "poele", "monde"],
       ["farine 250 g", "eau 230 ml | dont 150 ml chaude pour la pâte", "sel 2 g", "porc 400 g | haché", "chou-chinois 250 g", "ciboulette 20 g",
        "ail 3 piece", "gingembre 15 g", "sauce-soja 5 tbsp", "huile-sesame 1 tbsp", "huile-tournesol 3 tbsp", "vinaigre 3 tbsp",
        "riz-rond 250 g"],
       ["Mélanger la farine, le sel et l'eau chaude, pétrir 5 minutes jusqu'à une pâte lisse et laisser reposer 30 minutes sous un linge.",
        "Hacher finement le chou, le saler 10 minutes et l'essorer, puis le mélanger avec le porc, la ciboulette, l'ail et le gingembre râpés, une partie de la sauce soja et l'huile de sésame.",
        "Étaler la pâte très finement, découper des disques de 9 cm, garnir d'une cuillerée de farce et fermer en demi-lune en plissant un bord.",
        "Dorer les gyōza dans l'huile, 3 minutes, verser le reste d'eau, couvrir et cuire 6 minutes, puis découvrir jusqu'à ce que le fond soit croustillant ; recommencer.",
        "Cuire le riz et servir avec la sauce faite du reste de sauce soja et du vinaigre."],
       rest=30,
       storage="Les gyōza crus se congèlent 2 mois à plat ; cuits, ils se gardent 1 jour.")

recipe("tsukune-boulettes-poulet-tare", "Tsukune, boulettes de poulet laquées",
       "Les boulettes de poulet des izakaya : du poulet haché au gingembre, à la ciboulette et à l'œuf, poêlé puis laqué d'une sauce tare à la sauce soja et au sucre, servi avec du riz, un jaune d'œuf pour tremper si l'on veut, et des légumes.",
       4, 20, 20, ["plat", "poele", "monde"],
       ["poulet-filet 300 g", "poulet-haut-cuisse 300 g", "oeuf 1 piece", "gingembre 15 g", "ciboulette 20 g", "fecule-mais 20 g",
        "sauce-soja 5 tbsp", "sucre 30 g", "eau 50 ml", "huile-tournesol 2 tbsp", "graine-sesame 5 g", "riz-rond 300 g", "brocoli 300 g"],
       ["Hacher finement les deux viandes au couteau ou au robot.",
        "Les mélanger avec l'œuf, le gingembre râpé, la ciboulette ciselée, la fécule et du sel, et former des boulettes allongées avec les mains mouillées.",
        "Cuire le riz et le brocoli à la vapeur, 6 minutes.",
        "Dorer les boulettes dans l'huile, 4 minutes de chaque côté, puis couvrir et cuire 4 minutes à feu doux.",
        "Verser la sauce soja, le sucre et l'eau, laisser réduire 2 minutes en les roulant jusqu'à ce qu'elles soient laquées, et servir parsemé de sésame."],
       storage="Se garde 2 jours au réfrigérateur et 2 mois au congélateur.")

recipe("korokke-croquettes-pomme-de-terre-boeuf", "Korokke, croquettes de pomme de terre au bœuf",
       "Les croquettes des épiceries de quartier japonaises : une purée de pomme de terre mêlée de bœuf haché et d'oignon revenus, panée et dorée. Servies avec du chou émincé, du riz et une sauce au ketchup et à la sauce soja.",
       4, 40, 30, ["plat", "poele", "monde", "economique"],
       ["pomme-de-terre 800 g", "boeuf-hache 250 g", "oignon 1 piece", "sauce-soja 2 tbsp", "sucre 10 g", "muscade 1 g", "farine 40 g",
        "oeuf 2 piece", "chapelure 100 g", "huile-tournesol 6 tbsp", "chou-vert 250 g", "ketchup 60 g", "riz-rond 250 g"],
       ["Cuire les pommes de terre 20 minutes à l'eau salée, puis les écraser grossièrement.",
        "Faire revenir l'oignon haché et le bœuf, 6 minutes, avec la sauce soja, le sucre et la muscade, et mélanger à la purée ; laisser refroidir.",
        "Former huit galettes ovales, puis les passer dans la farine, l'œuf battu et la chapelure.",
        "Dorer les croquettes dans l'huile, 3 minutes de chaque côté, jusqu'à ce qu'elles soient bien croustillantes ; cuire le riz.",
        "Servir avec le chou émincé très finement et le ketchup relevé d'un trait de sauce soja."],
       storage="Les croquettes panées crues se congèlent 2 mois ; cuites, elles se gardent 2 jours.")

recipe("buta-kakuni-poitrine-braisee", "Buta no kakuni, poitrine de porc braisée",
       "Le porc fondant de Nagasaki : des cubes de poitrine blanchis puis braisés longuement dans la sauce soja, le sucre et le gingembre, jusqu'à ce que le gras devienne translucide et la viande se coupe à la baguette. Servi avec des œufs mollets dans la sauce, du riz et du pak-choi.",
       4, 20, 150, ["plat", "mijote", "monde"],
       ["porc-poitrine 800 g | en gros cubes", "gingembre 40 g", "ciboulette 15 g", "sauce-soja 8 tbsp", "sucre 50 g", "eau 800 ml",
        "oeuf 4 piece", "riz-rond 300 g", "pak-choi 400 g"],
       ["Blanchir la poitrine 10 minutes à l'eau bouillante, puis la rincer.",
        "La remettre dans une cocotte avec l'eau, le gingembre en tranches et le vert de la ciboulette, et mijoter 1 heure à couvert.",
        "Ajouter la sauce soja et le sucre, et cuire encore 1 heure 15 à découvert, en retournant les morceaux, jusqu'à ce que la sauce soit sirupeuse et la viande fondante.",
        "Cuire les œufs 7 minutes, les écaler et les rouler 10 minutes dans la sauce ; cuire le riz et le pak-choi.",
        "Servir le porc nappé de sauce avec les œufs coupés en deux, le riz et le pak-choi."],
       storage="Se garde 4 jours au réfrigérateur ; dégraisser à froid.")

recipe("yosenabe-marmite-poulet-tofu-chou", "Yosenabe, marmite au poulet, tofu et chou chinois",
       "La marmite d'hiver qu'on pose au milieu de la table : du poulet, du tofu, du chou chinois, des champignons, du poireau et des carottes cuits ensemble dans un bouillon léger à la sauce soja. On finit avec des nouilles dans le bouillon.",
       4, 25, 30, ["soupe", "plat", "mijote", "monde"],
       ["poulet-haut-cuisse 500 g | en morceaux", "tofu 300 g", "chou-chinois 500 g", "champignon 200 g", "poireau 1 piece", "carotte 2 piece",
        "bouillon-volaille 1 piece", "eau 1500 ml", "sauce-soja 5 tbsp", "sucre 10 g", "gingembre 15 g", "nouilles-oeufs 200 g", "jus-citron 2 tbsp"],
       ["Porter l'eau à ébullition avec le bouillon émietté, la sauce soja, le sucre et le gingembre en tranches.",
        "Ajouter le poulet et les carottes en rondelles, et cuire 10 minutes.",
        "Disposer par groupes le chou en tronçons, les champignons, le poireau en biais et le tofu en cubes, couvrir et cuire 10 minutes.",
        "Servir la marmite à table et se servir dans des bols, avec un trait de jus de citron.",
        "Cuire les nouilles dans le bouillon restant, 4 minutes, pour finir le repas."],
       storage="Le bouillon se garde 2 jours au réfrigérateur.")

recipe("hayashi-rice-boeuf-oignons-sauce", "Hayashi rice, bœuf et oignons en sauce brune",
       "Un plat yōshoku cousin du curry japonais : du bœuf en fines tranches et beaucoup d'oignons mijotés avec des champignons dans une sauce brune à la tomate, au vin rouge et au ketchup, servie sur du riz.",
       4, 20, 40, ["plat", "mijote", "monde"],
       ["boeuf-rumsteck 500 g | en tranches fines", "oignon 3 piece", "champignon 250 g", "beurre 30 g", "farine 30 g",
        "concentre-tomate 40 g", "ketchup 50 g", "vin-rouge 150 ml", "bouillon-boeuf 1 piece", "eau 500 ml", "sauce-soja 2 tbsp",
        "sucre 10 g", "riz-rond 300 g", "persil 10 g"],
       ["Faire fondre les oignons émincés dans le beurre, 15 minutes, jusqu'à ce qu'ils soient dorés.",
        "Ajouter le bœuf et les champignons émincés, et cuire 4 minutes, puis saupoudrer de farine et remuer 1 minute.",
        "Verser le vin, l'eau et le bouillon émietté, puis le concentré, le ketchup, la sauce soja et le sucre.",
        "Mijoter 20 minutes, jusqu'à ce que la sauce soit brune et nappante ; cuire le riz.",
        "Servir la sauce à côté du riz, parsemée de persil."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("spaghetti-napolitan-saucisse-poivron", "Spaghetti napolitan, saucisse, poivron et ketchup",
       "Les pâtes des cafés japonais d'après-guerre, qui n'ont rien d'italien : des spaghettis sautés avec de la saucisse, du poivron, de l'oignon et des champignons dans une sauce au ketchup et au beurre, servis avec du parmesan.",
       4, 15, 20, ["plat", "poele", "monde", "economique", "express"],
       ["spaghetti 400 g", "saucisse 3 piece | type Strasbourg ou knack", "poivron 1 piece", "oignon 1 piece", "champignon 150 g",
        "ketchup 150 g", "sauce-soja 1 tbsp", "beurre 30 g", "huile-tournesol 1 tbsp", "parmesan 30 g | râpé", "poivre 1 g"],
       ["Cuire les spaghettis 2 minutes de plus que le temps indiqué, pour qu'ils soient tendres, et les égoutter.",
        "Faire revenir la saucisse en rondelles, l'oignon et les champignons émincés dans l'huile, 5 minutes.",
        "Ajouter le poivron en lanières et cuire 2 minutes.",
        "Ajouter le ketchup, la sauce soja et le beurre, puis les spaghettis, et sauter 3 minutes à feu vif, jusqu'à ce qu'ils soient bien enrobés.",
        "Poivrer et servir avec le parmesan."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer à la poêle.")

# --- Petits-déjeuners ------------------------------------------------------------------------------

recipe("tamagoyaki-omelette-roulee-riz", "Tamagoyaki, omelette roulée, riz et soupe miso",
       "Le petit-déjeuner japonais : une omelette légèrement sucrée cuite en fines couches roulées les unes sur les autres, servie en tranches avec du riz, une soupe miso et du concombre.",
       4, 15, 25, ["petit-dejeuner", "sale", "poele", "monde"],
       ["oeuf 8 piece", "sucre 15 g", "sauce-soja 2 tbsp", "eau 660 ml | dont 4 cuillerées pour l'omelette", "huile-tournesol 2 tbsp", "riz-rond 250 g", "miso 40 g",
        "tofu 100 g", "ciboulette 10 g", "concombre 1 piece"],
       ["Cuire le riz ; battre les œufs avec le sucre, la sauce soja et un peu d'eau, sans faire mousser.",
        "Huiler une petite poêle à feu moyen et y verser une fine couche d'œuf ; quand elle est presque prise, la rouler vers soi.",
        "Pousser le rouleau au fond, huiler, verser une nouvelle couche en soulevant le rouleau pour qu'elle passe dessous, et rouler à nouveau ; recommencer jusqu'à la fin de l'œuf.",
        "Laisser reposer 2 minutes et couper en tranches épaisses.",
        "Chauffer l'eau avec le tofu en dés, y délayer le miso hors du feu, et servir avec l'omelette, le riz, la ciboulette et le concombre."],
       storage="L'omelette se garde 1 jour au réfrigérateur et se mange froide.")

recipe("tamago-sando-sandwich-oeuf", "Tamago sando, sandwich à l'œuf à la japonaise",
       "Le sandwich des konbini : du pain de mie très moelleux garni d'une salade d'œufs durs écrasés à la mayonnaise, avec un peu de lait et de sucre pour la rendre crémeuse. On retire la croûte et on coupe en deux.",
       4, 15, 10, ["petit-dejeuner", "sale", "monde", "express"],
       ["oeuf 8 piece", "mayonnaise 80 g", "lait 2 tbsp", "sucre 5 g", "moutarde 5 g", "poivre 1 g", "pain-de-mie 240 g | 8 tranches",
        "beurre 20 g | mou"],
       ["Cuire les œufs 10 minutes dans l'eau bouillante, les refroidir et les écaler.",
        "Écraser les jaunes avec la mayonnaise, le lait, le sucre, la moutarde, le poivre et du sel jusqu'à une crème lisse.",
        "Hacher les blancs et les mélanger à la crème.",
        "Beurrer finement les tranches de pain, étaler une couche épaisse de garniture et refermer.",
        "Retirer la croûte et couper chaque sandwich en deux."],
       storage="Se garde 1 jour au réfrigérateur, bien filmé.")

# --- Desserts -------------------------------------------------------------------------------------

recipe("dorayaki-crepes-epaisses-haricots-rouges", "Dorayaki, pancakes japonais à la pâte de haricots rouges",
       "Le goûter japonais : deux petits pancakes épais au miel, collés par une pâte sucrée de haricots rouges écrasés. Les haricots rouges remplacent ici les azukis, plus doux et plus fins.",
       6, 30, 25, ["dessert", "poele", "monde"],
       ["farine 150 g", "oeuf 3 piece", "sucre 120 g | dont 50 g pour la garniture", "miel 30 g", "levure-chimique 5 g", "eau 60 ml",
        "huile-tournesol 1 tbsp", "haricot-rouge 400 g | égouttés", "sel 1 g"],
       ["Écraser les haricots rouges en purée avec une partie du sucre et le sel, puis les faire sécher 10 minutes à feu doux en remuant, jusqu'à une pâte épaisse ; laisser refroidir.",
        "Fouetter les œufs avec le reste du sucre et le miel jusqu'à ce que le mélange blanchisse, puis ajouter la farine, la levure et l'eau.",
        "Laisser reposer la pâte 15 minutes.",
        "Essuyer une poêle à peine huilée et y cuire de petites louches de pâte, 2 minutes, jusqu'à ce que des bulles apparaissent, puis 1 minute de l'autre côté.",
        "Coller les pancakes deux par deux avec une couche de pâte de haricots."],
       rest=15,
       storage="Se gardent 2 jours dans une boîte, filmés.")

recipe("castella-gateau-eponge-miel", "Castella, gâteau éponge au miel",
       "Le gâteau de Nagasaki hérité des marchands portugais : une génoise très dense et humide au miel, cuite lentement dans un moule rectangulaire, qui se tranche en rectangles réguliers. Il est meilleur le lendemain.",
       8, 20, 50, ["dessert", "four", "monde"],
       ["oeuf 5 piece", "sucre 150 g", "miel 40 g", "lait 3 tbsp", "farine 150 g", "huile-tournesol 1 tbsp"],
       ["Préchauffer le four à 160 °C et chemiser un moule à cake de papier cuisson.",
        "Fouetter les œufs et le sucre au bain-marie tiède, puis hors du feu 10 minutes, jusqu'à ce que le mélange triple et forme un ruban.",
        "Ajouter le miel tiédi avec le lait, puis incorporer la farine tamisée en trois fois, délicatement, et enfin l'huile.",
        "Verser dans le moule, frapper le moule pour chasser les bulles et cuire 45 à 50 minutes, jusqu'à ce que le dessus soit brun et qu'une lame ressorte sèche.",
        "Démouler, envelopper le gâteau chaud dans du film et le laisser reposer une nuit avant de le trancher."],
       rest=480,
       storage="Se garde 5 jours bien emballé.")

recipe("cheesecake-japonais-souffle", "Cheesecake japonais soufflé",
       "Le gâteau au fromage léger comme un soufflé : une base de fromage frais, de beurre et de jaunes d'œufs allégée de blancs montés en meringue, cuite doucement au bain-marie pour qu'il tremble et ne craque pas.",
       8, 30, 70, ["dessert", "four", "monde"],
       ["fromage-frais 250 g", "beurre 50 g", "lait 100 ml", "oeuf 5 piece", "sucre 100 g", "farine 40 g", "fecule-mais 20 g",
        "jus-citron 2 tbsp", "sucre-glace 10 g"],
       ["Préchauffer le four à 150 °C et chemiser un moule rond de papier cuisson, bords compris.",
        "Faire fondre le fromage frais, le beurre et le lait au bain-marie en fouettant, puis ajouter les jaunes, la farine, la fécule et le jus de citron.",
        "Monter les blancs en neige en ajoutant le sucre peu à peu, jusqu'à des becs souples et brillants.",
        "Incorporer délicatement les blancs en trois fois, verser dans le moule posé dans un plat d'eau chaude et cuire 1 heure 10, jusqu'à ce que le dessus soit doré et le centre encore tremblotant.",
        "Laisser refroidir dans le four entrouvert, réfrigérer au moins 3 heures et saupoudrer de sucre glace."],
       rest=180,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("daigaku-imo-patate-douce-caramel-sesame", "Daigaku imo, patate douce caramélisée au sésame",
       "La « patate douce des étudiants » des goûters japonais : des morceaux de patate douce dorés à la poêle, enrobés d'un caramel au miel et à la sauce soja, parsemés de sésame noir ou blond. Croustillants dehors et fondants dedans.",
       4, 10, 25, ["dessert", "poele", "monde"],
       ["patate-douce 600 g", "huile-tournesol 4 tbsp", "sucre 50 g", "miel 30 g", "eau 2 tbsp", "sauce-soja 1 tsp", "graine-sesame 10 g"],
       ["Couper la patate douce en gros morceaux irréguliers, les rincer et bien les sécher.",
        "Les dorer dans l'huile à feu moyen, 12 à 15 minutes, en les retournant, jusqu'à ce qu'ils soient tendres et croustillants ; les égoutter.",
        "Dans une poêle propre, chauffer le sucre, le miel, l'eau et la sauce soja, 2 minutes, jusqu'à ce que le sirop épaississe et blondisse.",
        "Ajouter les patates douces et les enrober en remuant, 1 minute.",
        "Parsemer de sésame et laisser tiédir sur du papier cuisson, sans les empiler, pour que le caramel durcisse."],
       storage="À manger le jour même.")
