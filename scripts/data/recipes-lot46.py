# Quarante-sixième lot de recettes originales — exécuté par scripts/generate-recipes-lot46.py.
# Afrique subsaharienne (tag « monde ») : 24 plats, 2 petits-déjeuners et 4 desserts, pour porter la
# région de 20 à 50 recettes (mafé, yassa, jollof, thiéboudienne, suya, kedjenou, poulet DG,
# piri-piri, sauce gombo, doro wat, bobotie, bredie, bunny chow, chakalaka et pilau existent déjà).
# L'huile de palme, les feuilles de manioc et de ndolé, l'attiéké, le mil, le berbéré et les
# haricots niébé manquent au catalogue : la recette le dit et propose ce qui s'en approche.
# Aucun nouvel ingrédient.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Afrique de l'Ouest ------------------------------------------------------------------------

recipe("thiebou-yapp-riz-boeuf-senegalais", "Thiébou yapp, riz au bœuf à la sénégalaise",
       "Le riz à la viande du Sénégal, cousin du thiéboudienne : du bœuf mariné à l'ail et au persil, saisi puis mijoté avec beaucoup d'oignons, de la moutarde et du vinaigre, et du riz cuit dans la sauce jusqu'à en prendre toute la couleur.",
       4, 25, 70, ["plat", "mijote", "monde"],
       ["boeuf-paleron 700 g | en cubes", "ail 5 piece", "persil 20 g", "piment 2 g", "oignon 4 piece", "moutarde 20 g", "vinaigre 3 tbsp",
        "concentre-tomate 30 g", "bouillon-boeuf 1 piece", "eau 900 ml", "laurier 2 piece", "huile-tournesol 4 tbsp", "riz 350 g",
        "jus-citron 2 tbsp"],
       ["Piler l'ail avec le persil, le piment et du sel, en frotter le bœuf et laisser mariner 20 minutes.",
        "Saisir le bœuf dans l'huile, 8 minutes, jusqu'à ce qu'il soit bien doré, puis ajouter les oignons émincés et les faire fondre 15 minutes.",
        "Ajouter la moutarde, le vinaigre, le concentré, le laurier, l'eau et le bouillon émietté, et mijoter 30 minutes à couvert.",
        "Ajouter le riz rincé, couvrir et cuire 20 minutes à feu doux, jusqu'à ce qu'il ait absorbé la sauce et soit tendre.",
        "Arroser de jus de citron et servir."],
       rest=20,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("poulet-braise-moutarde-sauce-crudites", "Poulet braisé à l'ivoirienne, sauce crudités, riz",
       "Le poulet des maquis d'Abidjan : des cuisses marinées à l'oignon, à l'ail, au gingembre, à la moutarde et au piment, grillées jusqu'à ce que la peau soit croustillante, servies avec une sauce crue de tomates, d'oignon et de concombre au citron. L'attiéké d'origine est remplacé par du riz.",
       4, 20, 45, ["plat", "four", "monde"],
       ["poulet-cuisse 4 piece", "oignon 2 piece", "ail 4 piece", "gingembre 20 g", "moutarde 30 g", "piment 2 g", "jus-citron 4 tbsp",
        "huile-tournesol 3 tbsp", "tomate 3 piece", "concombre 1 piece", "persil 15 g", "riz 300 g"],
       ["Mixer un oignon avec l'ail, le gingembre, la moutarde, le piment, la moitié du jus de citron, l'huile et du sel, et en enrober les cuisses incisées ; laisser mariner au moins 1 heure.",
        "Préchauffer le four à 210 °C et rôtir le poulet 40 à 45 minutes sur une grille, en le retournant à mi-cuisson, jusqu'à ce que la peau soit croustillante.",
        "Cuire le riz selon le paquet.",
        "Couper les tomates, le concombre et l'autre oignon en petits dés, et les assaisonner du reste du jus de citron, du persil et de sel.",
        "Servir le poulet avec le riz et la sauce crudités."],
       rest=60,
       storage="Le poulet se garde 3 jours au réfrigérateur ; la sauce crudités, 1 jour.")

recipe("red-red-haricots-plantain-frit", "Red red, haricots à la tomate et plantain frit",
       "Le plat populaire du Ghana, appelé ainsi pour sa double couleur rouge : des haricots mijotés dans une sauce tomate à l'oignon, au gingembre et au piment, avec des bananes plantain mûres frites. Le paprika remplace l'huile de palme rouge d'origine.",
       4, 15, 35, ["plat", "mijote", "monde", "economique"],
       ["haricot-rouge 800 g | égouttés", "oignon 2 piece", "tomate-concassee 400 g", "gingembre 15 g", "ail 2 piece", "piment 2 g",
        "paprika 6 g", "huile-tournesol 5 tbsp", "eau 200 ml", "banane-plantain 3 piece | bien mûres", "oeuf 4 piece"],
       ["Faire fondre les oignons émincés dans la moitié de l'huile avec le paprika, 8 minutes.",
        "Ajouter l'ail, le gingembre et le piment, puis les tomates et l'eau, et cuire 10 minutes.",
        "Ajouter les haricots, en écraser un peu pour lier la sauce et mijoter 15 minutes ; cuire les œufs 10 minutes.",
        "Frire les plantains en tranches en biais dans le reste d'huile, 3 minutes de chaque côté, jusqu'à ce qu'ils soient caramélisés.",
        "Servir les haricots avec le plantain et un œuf dur."],
       storage="Les haricots se gardent 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("fataya-chaussons-poisson-sauce-tomate", "Fataya, chaussons sénégalais au poisson, sauce tomate",
       "Les chaussons frits des marchés de Dakar : une pâte simple garnie de poisson émietté revenu avec de l'oignon, du persil et du piment, frite jusqu'à être dorée et servie avec une sauce tomate pimentée et une salade.",
       4, 50, 30, ["plat", "poele", "monde"],
       ["farine 300 g", "beurre 50 g", "eau 130 ml", "levure-chimique 4 g", "sel 4 g", "cabillaud 400 g", "oignon 2 piece", "persil 20 g",
        "ail 2 piece", "piment 2 g", "huile-tournesol 120 ml", "tomate-concassee 300 g", "jus-citron 2 tbsp", "salade 1 piece"],
       ["Sabler la farine, la levure, le sel et le beurre, ajouter l'eau et pétrir 5 minutes, puis laisser reposer 20 minutes.",
        "Pocher le poisson 6 minutes, l'émietter et le mélanger avec un oignon haché revenu 5 minutes, le persil, l'ail, la moitié du piment et le jus de citron.",
        "Étaler la pâte, découper des disques de 10 cm, garnir, refermer en demi-lune et souder les bords à la fourchette.",
        "Frire les fataya dans l'huile chaude, 3 minutes de chaque côté, jusqu'à ce qu'ils soient dorés, puis les égoutter.",
        "Cuire les tomates avec l'autre oignon et le reste du piment, 10 minutes, et servir la sauce avec les chaussons et la salade."],
       rest=20,
       storage="Les chaussons se gardent 2 jours au réfrigérateur ; réchauffer au four.")

recipe("pepe-soupe-poisson-pimentee", "Pépé soupe, soupe de poisson pimentée",
       "La soupe très épicée du Cameroun et du Nigeria, qu'on dit souveraine contre le rhume : du poisson et des pommes de terre cuits dans un bouillon au piment, au gingembre, à l'ail et aux herbes, avec du citron.",
       4, 20, 35, ["soupe", "plat", "monde"],
       ["cabillaud 700 g | en gros morceaux", "pomme-de-terre 500 g", "oignon 1 piece", "tomate 2 piece", "ail 4 piece", "gingembre 20 g",
        "piment 3 g", "basilic 15 g", "persil 15 g", "bouillon-legumes 1 piece", "eau 1500 ml", "jus-citron 3 tbsp"],
       ["Mixer l'oignon, l'ail, le gingembre, les tomates et le piment.",
        "Porter l'eau à ébullition avec cette pâte et le bouillon émietté, et cuire 10 minutes.",
        "Ajouter les pommes de terre en morceaux et cuire 15 minutes, jusqu'à ce qu'elles soient tendres.",
        "Poser le poisson dans la soupe et cuire 8 minutes à frémissement, sans remuer, jusqu'à ce qu'il soit nacré.",
        "Ajouter les herbes ciselées et le jus de citron, saler et servir très chaud."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("ndole-crevettes-boeuf-arachides", "Ndolé aux crevettes et au bœuf, plantain",
       "Le plat national du Cameroun : un ragoût de feuilles amères cuites dans une crème de cacahuètes, avec du bœuf et des crevettes. Les épinards remplacent ici les feuilles de ndolé, introuvables, ce qui donne un plat plus doux. Servi avec du plantain.",
       4, 30, 80, ["plat", "mijote", "monde"],
       ["boeuf-paleron 500 g | en petits cubes", "crevette 300 g | décortiquées", "epinard 600 g", "cacahuete 150 g | non salées",
        "oignon 2 piece", "ail 3 piece", "gingembre 15 g", "bouillon-boeuf 1 piece", "eau 800 ml", "huile-tournesol 4 tbsp",
        "piment 1 g", "banane-plantain 3 piece | mûres"],
       ["Cuire le bœuf dans l'eau avec un oignon, le bouillon et du sel, 50 minutes à frémissement ; garder le bouillon.",
        "Torréfier les cacahuètes à sec, 5 minutes, puis les mixer avec un peu de bouillon en une crème lisse.",
        "Faire revenir l'autre oignon, l'ail et le gingembre hachés dans l'huile, 5 minutes, puis ajouter les épinards hachés et les faire tomber.",
        "Ajouter la crème de cacahuètes, le bœuf et une louche de bouillon, et mijoter 15 minutes en remuant, puis les crevettes et le piment, 4 minutes.",
        "Cuire les plantains épluchés 20 minutes à l'eau salée et servir avec le ndolé."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("light-soup-poulet-ghaneenne", "Light soup, soupe ghanéenne au poulet et à la tomate",
       "La soupe claire du Ghana : du poulet cuit avec des tomates, de l'oignon et du piment mixés, au gingembre, jusqu'à obtenir un bouillon rouge et parfumé. On la sert avec du riz ou des pommes de terre.",
       4, 20, 50, ["soupe", "plat", "mijote", "monde", "economique"],
       ["poulet-haut-cuisse 900 g | en morceaux", "tomate 5 piece", "oignon 2 piece", "gingembre 20 g", "ail 3 piece", "piment 2 g",
        "aubergine 1 piece", "bouillon-volaille 1 piece", "eau 1500 ml", "basilic 10 g", "riz 250 g"],
       ["Mettre le poulet dans une cocotte avec un oignon émincé, le gingembre et l'ail râpés et du sel, couvrir et laisser suer 10 minutes à feu doux.",
        "Ajouter l'eau, le bouillon, les tomates entières, l'aubergine en morceaux et l'autre oignon, et cuire 20 minutes.",
        "Retirer les tomates, l'aubergine et l'oignon, les mixer avec le piment et les remettre dans la soupe.",
        "Mijoter encore 15 minutes, jusqu'à ce que le poulet soit tendre ; cuire le riz.",
        "Parsemer de basilic et servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("amiwo-pate-mais-rouge-poulet", "Amiwo, pâte de maïs rouge au poulet",
       "Le plat de fête du Bénin et du Togo : une pâte de farine de maïs cuite dans un bouillon de tomate, d'oignon et d'épices, qui prend une belle couleur rouge, servie avec du poulet mijoté dans la même sauce.",
       4, 20, 60, ["plat", "mijote", "monde", "economique"],
       ["poulet-cuisse 4 piece", "oignon 2 piece", "tomate-concassee 400 g", "concentre-tomate 40 g", "ail 3 piece", "gingembre 15 g",
        "piment 2 g", "bouillon-volaille 1 piece", "eau 1200 ml", "huile-tournesol 4 tbsp", "farine-mais 300 g"],
       ["Dorer le poulet dans l'huile, 8 minutes, puis ajouter les oignons émincés, l'ail, le gingembre et le piment, 5 minutes.",
        "Ajouter les tomates, le concentré, l'eau et le bouillon, et mijoter 30 minutes.",
        "Retirer le poulet et garder au chaud ; mesurer la sauce et en laisser environ la moitié dans la cocotte.",
        "Verser la farine de maïs en pluie dans la sauce frémissante en remuant vigoureusement, et cuire 15 minutes en remuant, jusqu'à une pâte ferme qui se détache des bords.",
        "Servir la pâte rouge moulée dans un bol avec le poulet et le reste de la sauce."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("ragout-boeuf-nigerian-tomate-riz", "Ragoût de bœuf nigérian à la tomate et aux poivrons, riz",
       "Le « stew » rouge de tous les repas au Nigeria : du bœuf mijoté, puis frit, et cuit dans une sauce épaisse de poivrons, de tomates, d'oignon et de piment mixés, au curry et au thym. Servi avec du riz blanc et du plantain.",
       4, 25, 100, ["plat", "mijote", "monde", "batch-cooking"],
       ["boeuf-paleron 700 g | en cubes", "poivron 3 piece", "tomate 4 piece", "oignon 2 piece", "piment 2 g", "ail 3 piece", "gingembre 15 g",
        "curry 3 g", "thym 1 g", "laurier 2 piece", "bouillon-boeuf 1 piece", "eau 800 ml", "huile-tournesol 4 tbsp", "riz 300 g",
        "banane-plantain 2 piece | mûres"],
       ["Cuire le bœuf avec un oignon, l'ail, le gingembre, le curry, le thym, le bouillon et l'eau, 1 heure à frémissement ; garder le bouillon.",
        "Mixer les poivrons, les tomates, l'autre oignon et le piment, et réduire ce mélange à sec 15 minutes dans une casserole.",
        "Dorer le bœuf égoutté dans la moitié de l'huile, 5 minutes, puis ajouter la purée réduite, le laurier et une louche de bouillon.",
        "Mijoter 20 minutes, jusqu'à ce que la sauce soit épaisse et que l'huile remonte ; cuire le riz.",
        "Frire les plantains en tranches dans le reste d'huile et servir avec le riz et le ragoût."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

# --- Afrique centrale ----------------------------------------------------------------------------

recipe("pondu-feuilles-maquereau-riz", "Pondu aux épinards et au maquereau, riz",
       "Le ragoût de feuilles du Congo : des feuilles pilées mijotées longuement avec de l'oignon, de l'ail, du poivron et du poisson, liées à la cacahuète. Les épinards et le maquereau en conserve remplacent les feuilles de manioc et le poisson fumé d'origine.",
       4, 20, 40, ["plat", "mijote", "monde", "economique"],
       ["epinard 800 g", "maquereau-boite 250 g | égoutté", "oignon 2 piece", "ail 3 piece", "poivron 1 piece", "beurre-cacahuete 60 g",
        "piment 1 g", "huile-tournesol 3 tbsp", "eau 300 ml", "riz 300 g"],
       ["Hacher finement les épinards.",
        "Faire revenir les oignons, l'ail et le poivron hachés dans l'huile, 8 minutes.",
        "Ajouter les épinards et l'eau, et mijoter 20 minutes à couvert, jusqu'à ce qu'ils soient très fondants.",
        "Délayer le beurre de cacahuète dans un peu de jus de cuisson, l'ajouter avec le maquereau émietté et le piment, et cuire 10 minutes ; cuire le riz.",
        "Rectifier le sel et servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("liboke-poisson-papillote", "Liboké de poisson en papillote",
       "La papillote du Congo, cuite traditionnellement dans des feuilles de bananier : du poisson blanc mariné à l'ail, au piment et au citron, enfermé avec des tomates, de l'oignon et du poivron, et cuit à l'étouffée. Servi avec des bananes plantain.",
       4, 20, 30, ["plat", "four", "monde"],
       ["cabillaud 700 g | en 4 pavés", "ail 3 piece", "piment 2 g", "jus-citron 3 tbsp", "tomate 3 piece", "oignon 1 piece", "poivron 1 piece",
        "persil 15 g", "huile-tournesol 2 tbsp", "banane-plantain 3 piece | mûres"],
       ["Mariner le poisson avec l'ail râpé, le piment, le jus de citron et du sel, 15 minutes.",
        "Préchauffer le four à 200 °C ; couper les tomates, l'oignon et le poivron en lamelles.",
        "Sur quatre grandes feuilles de papier cuisson, poser les légumes, le poisson, le persil et un filet d'huile, puis fermer hermétiquement.",
        "Cuire 20 minutes au four, jusqu'à ce que le poisson s'effeuille ; cuire les plantains épluchés 20 minutes à l'eau salée.",
        "Servir les papillotes ouvertes à table avec les plantains."],
       storage="Meilleur tout juste fait.")

# --- Afrique de l'Est et Corne de l'Afrique ------------------------------------------------------

recipe("nyama-choma-ugali-kachumbari", "Nyama choma, bœuf grillé, ugali et kachumbari",
       "La viande grillée des week-ends au Kenya et en Tanzanie : du bœuf mariné au citron et à l'ail, grillé, servi avec l'ugali, une pâte ferme de farine de maïs, et le kachumbari, une salade de tomates, d'oignon et de piment.",
       4, 25, 30, ["plat", "four", "monde"],
       ["boeuf-plat-cotes 800 g | en morceaux", "jus-citron 4 tbsp", "ail 4 piece", "huile-tournesol 2 tbsp", "farine-mais 300 g", "eau 900 ml",
        "tomate 4 piece", "oignon-rouge 1 piece", "piment 1 g", "coriandre 15 g"],
       ["Mariner le bœuf avec la moitié du jus de citron, l'ail écrasé, l'huile et du sel, au moins 30 minutes.",
        "Préchauffer le four en position gril et griller la viande 25 à 30 minutes, en la retournant, jusqu'à ce qu'elle soit bien dorée.",
        "Porter l'eau salée à ébullition, verser la farine de maïs en pluie en remuant à la cuillère en bois, et cuire 10 minutes en écrasant les grumeaux, jusqu'à une pâte ferme.",
        "Couper les tomates et l'oignon rouge en petits dés et les assaisonner du reste du jus de citron, du piment, de la coriandre et du sel.",
        "Servir la viande coupée en morceaux avec l'ugali façonné en dôme et le kachumbari."],
       rest=30,
       storage="La viande se garde 2 jours au réfrigérateur ; l'ugali, 1 jour.")

recipe("sukuma-wiki-ugali-oeufs", "Sukuma wiki, chou sauté à la tomate, ugali et œufs",
       "Le plat qui « fait tenir la semaine » au Kenya : du chou vert émincé sauté avec de l'oignon, de la tomate et un peu de piment, servi avec l'ugali, la pâte de maïs, et des œufs au plat.",
       4, 15, 25, ["plat", "poele", "monde", "economique"],
       ["chou-vert 600 g", "oignon 2 piece", "tomate 3 piece", "ail 2 piece", "piment 1 g", "bouillon-legumes 1 piece", "huile-tournesol 3 tbsp",
        "farine-mais 300 g", "eau 900 ml", "oeuf 8 piece"],
       ["Émincer le chou très finement.",
        "Faire revenir les oignons et l'ail hachés dans deux cuillerées d'huile, 5 minutes, puis ajouter les tomates en dés et le piment, 5 minutes.",
        "Ajouter le chou et le bouillon émietté, et sauter 8 minutes, jusqu'à ce qu'il soit tendre mais encore vert.",
        "Préparer l'ugali : verser la farine de maïs en pluie dans l'eau bouillante salée et cuire 10 minutes en remuant, jusqu'à une pâte ferme.",
        "Cuire les œufs au plat dans le reste d'huile et servir avec le chou et l'ugali."],
       storage="Le chou se garde 2 jours au réfrigérateur.")

recipe("tibs-boeuf-saute-ethiopien", "Tibs, bœuf sauté à l'éthiopienne",
       "Le plat de fête d'Éthiopie : des morceaux de bœuf saisis avec de l'oignon, de la tomate, du poivron et du piment, parfumés d'un beurre épicé au gingembre, à l'ail et au cumin. Le berbéré est remplacé par un mélange de paprika, de piment et d'épices.",
       4, 20, 20, ["plat", "poele", "monde"],
       ["boeuf-rumsteck 600 g | en cubes", "oignon 2 piece", "tomate 2 piece", "poivron 1 piece", "ail 3 piece", "gingembre 15 g",
        "paprika 5 g", "piment 2 g", "cumin 1 g", "cannelle 1 g", "beurre 40 g", "huile-tournesol 1 tbsp", "thym 1 g", "riz 300 g"],
       ["Faire fondre le beurre avec l'ail et le gingembre râpés, le paprika, le piment, le cumin et la cannelle, 2 minutes à feu doux, jusqu'à ce qu'il embaume.",
        "Saisir le bœuf dans l'huile à feu très vif, 3 minutes, jusqu'à ce qu'il soit doré.",
        "Ajouter les oignons et le poivron émincés et le thym, et sauter 5 minutes.",
        "Ajouter les tomates en dés et le beurre épicé, et cuire 4 minutes, jusqu'à ce que la sauce enrobe la viande ; cuire le riz.",
        "Servir aussitôt avec le riz."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("shiro-wat-pois-chiches-oeufs", "Shiro wat, ragoût de farine de pois chiches, œufs",
       "Le plat de jeûne d'Éthiopie et d'Érythrée : une sauce veloutée de farine de pois chiches cuite avec beaucoup d'oignons, d'ail, de tomate et d'épices rouges, servie avec des œufs durs et du pain ou du riz.",
       4, 15, 35, ["plat", "mijote", "monde", "economique"],
       ["farine-pois-chiche 150 g", "oignon 3 piece", "ail 4 piece", "gingembre 15 g", "tomate 2 piece", "paprika 6 g", "piment 2 g",
        "cumin 1 g", "huile-olive 5 tbsp", "eau 900 ml", "oeuf 6 piece", "pain 300 g"],
       ["Faire fondre les oignons très finement hachés à sec, 5 minutes, puis avec l'huile, 10 minutes, jusqu'à ce qu'ils soient dorés.",
        "Ajouter l'ail, le gingembre, les tomates en dés et les épices, et cuire 5 minutes.",
        "Verser l'eau chaude, puis la farine de pois chiches en pluie en fouettant pour éviter les grumeaux.",
        "Cuire 15 minutes à feu doux en remuant, jusqu'à une sauce épaisse et lisse ; cuire les œufs 10 minutes.",
        "Servir le shiro avec les œufs coupés en deux et le pain."],
       storage="Se garde 3 jours au réfrigérateur ; détendre avec un peu d'eau.")

recipe("matoke-plantain-vert-boeuf", "Matoke, bananes plantain vertes mijotées au bœuf",
       "Le plat de tous les jours en Ouganda : des bananes plantain vertes épluchées, mijotées avec du bœuf, des tomates, de l'oignon et du poivron jusqu'à devenir fondantes et légèrement écrasées dans la sauce.",
       4, 25, 70, ["plat", "mijote", "monde"],
       ["banane-plantain 4 piece | vertes", "boeuf-paleron 500 g | en cubes", "oignon 2 piece", "tomate 4 piece", "poivron 1 piece", "ail 3 piece",
        "curry 3 g", "bouillon-boeuf 1 piece", "eau 700 ml", "huile-tournesol 2 tbsp", "coriandre 15 g", "jus-citron 2 tbsp"],
       ["Éplucher les plantains en entaillant la peau dans la longueur, les couper en tronçons et les plonger dans l'eau citronnée.",
        "Dorer le bœuf dans l'huile, 8 minutes, puis ajouter les oignons, l'ail et le poivron, 5 minutes.",
        "Ajouter les tomates en dés, le curry, l'eau et le bouillon émietté, et mijoter 35 minutes.",
        "Ajouter les plantains égouttés et cuire 20 minutes à couvert, jusqu'à ce qu'ils soient tendres, puis en écraser une partie pour épaissir.",
        "Parsemer de coriandre et servir."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("samaki-wa-kupaka-poisson-coco", "Samaki wa kupaka, poisson grillé à la sauce coco",
       "Le poisson de la côte swahilie, de Mombasa à Zanzibar : du poisson mariné au citron, à l'ail et au curcuma, grillé puis nappé d'une sauce au lait de coco, au gingembre, à la tomate et au piment. Servi avec du riz.",
       4, 20, 30, ["plat", "four", "monde"],
       ["cabillaud 700 g | en pavés", "jus-citron 3 tbsp", "ail 4 piece", "curcuma 2 g", "gingembre 20 g", "lait-coco 400 ml", "tomate 2 piece",
        "oignon 1 piece", "piment 2 g", "coriandre 15 g", "huile-tournesol 2 tbsp", "riz 300 g"],
       ["Mariner le poisson avec le jus de citron, la moitié de l'ail râpé, le curcuma et du sel, 20 minutes.",
        "Faire revenir l'oignon haché dans l'huile, 5 minutes, puis le reste de l'ail, le gingembre râpé, le piment et les tomates en dés, 5 minutes.",
        "Verser le lait de coco et mijoter 10 minutes, jusqu'à ce que la sauce épaississe ; cuire le riz.",
        "Préchauffer le four en position gril et griller le poisson 8 minutes, puis le napper de sauce et griller encore 3 minutes.",
        "Parsemer de coriandre et servir avec le riz."],
       rest=20,
       storage="Se garde 1 jour au réfrigérateur.")

recipe("githeri-mais-haricots-boeuf", "Githeri, maïs et haricots au bœuf",
       "Le plat des Kikuyu du Kenya, devenu celui des cantines scolaires : du maïs et des haricots mijotés avec du bœuf, de l'oignon, de la tomate et des pommes de terre, nourrissant et simple.",
       4, 15, 50, ["plat", "mijote", "monde", "economique", "batch-cooking"],
       ["mais 400 g | égoutté", "haricot-rouge 400 g | égouttés", "boeuf-hache 400 g", "pomme-de-terre 400 g", "oignon 2 piece", "tomate 3 piece",
        "ail 2 piece", "curry 3 g", "bouillon-boeuf 1 piece", "eau 500 ml", "huile-tournesol 2 tbsp", "coriandre 15 g"],
       ["Faire revenir les oignons et l'ail hachés dans l'huile, 5 minutes, puis le bœuf, 6 minutes.",
        "Ajouter les tomates en dés et le curry, et cuire 5 minutes.",
        "Ajouter les pommes de terre en cubes, l'eau et le bouillon émietté, et cuire 20 minutes.",
        "Ajouter le maïs et les haricots, et mijoter 15 minutes, jusqu'à ce que le tout soit bien lié.",
        "Parsemer de coriandre et servir."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("mchuzi-wa-kuku-curry-poulet-tanzanien", "Mchuzi wa kuku, curry de poulet tanzanien",
       "Le curry de poulet de Tanzanie, marqué par les cuisines indienne et swahilie : du poulet mijoté dans une sauce de tomates, d'oignons et de lait de coco, au curry, au gingembre et à la cannelle, avec des pommes de terre. Servi avec du riz ou des chapatis.",
       4, 20, 45, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 900 g | en morceaux", "pomme-de-terre 400 g", "oignon 2 piece", "tomate 3 piece", "ail 3 piece", "gingembre 20 g",
        "curry 6 g", "cannelle 1 g", "lait-coco 200 ml", "eau 300 ml", "huile-tournesol 3 tbsp", "coriandre 15 g", "riz 300 g"],
       ["Faire fondre les oignons émincés dans l'huile, 10 minutes, jusqu'à ce qu'ils soient dorés.",
        "Ajouter l'ail et le gingembre râpés, le curry et la cannelle, 1 minute, puis le poulet, et le dorer 5 minutes.",
        "Ajouter les tomates en dés, les pommes de terre en morceaux et l'eau, et mijoter 25 minutes.",
        "Verser le lait de coco et cuire 5 minutes, jusqu'à ce que la sauce soit onctueuse ; cuire le riz.",
        "Parsemer de coriandre et servir avec le riz."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("caril-camarao-crevettes-coco-mozambique", "Caril de camarão, curry de crevettes au coco du Mozambique",
       "Le curry de crevettes de la côte mozambicaine, entre influences portugaises et indiennes : des crevettes cuites dans une sauce au lait de coco, à la tomate, à l'ail et au piment, avec du curry et du citron. Servi avec du riz.",
       4, 15, 25, ["plat", "mijote", "monde"],
       ["crevette 600 g | décortiquées", "lait-coco 400 ml", "tomate 3 piece", "oignon 1 piece", "ail 4 piece", "piment 2 g", "curry 4 g",
        "jus-citron 2 tbsp", "huile-tournesol 2 tbsp", "coriandre 15 g", "riz 300 g"],
       ["Cuire le riz selon le paquet.",
        "Faire revenir l'oignon et l'ail hachés dans l'huile, 5 minutes, puis le curry et le piment, 1 minute.",
        "Ajouter les tomates en dés et cuire 8 minutes, jusqu'à ce qu'elles fondent.",
        "Verser le lait de coco, mijoter 5 minutes, puis ajouter les crevettes et cuire 4 minutes, jusqu'à ce qu'elles soient roses.",
        "Arroser de jus de citron, parsemer de coriandre et servir avec le riz."],
       storage="Se garde 1 jour au réfrigérateur.")

# --- Afrique australe, Madagascar et Cap-Vert ---------------------------------------------------

recipe("potjiekos-agneau-legumes", "Potjiekos, ragoût d'agneau en cocotte aux légumes",
       "Le ragoût sud-africain cuit en marmite de fonte sur les braises : de l'agneau doré puis mijoté longuement, recouvert de couches de légumes qu'on ne remue pas, pommes de terre, carottes, courge et haricots verts, qui cuisent dans la vapeur.",
       4, 25, 150, ["plat", "mijote", "monde", "batch-cooking"],
       ["agneau 800 g | collier ou épaule, en morceaux", "oignon 2 piece", "ail 3 piece", "curry 3 g", "paprika 3 g", "thym 1 g",
        "concentre-tomate 30 g", "vin-rouge 150 ml", "bouillon-boeuf 1 piece", "eau 400 ml", "pomme-de-terre 600 g", "carotte 3 piece",
        "butternut 400 g", "haricot-vert 200 g", "huile-tournesol 2 tbsp"],
       ["Dorer l'agneau dans l'huile, 10 minutes, dans une cocotte en fonte, puis ajouter les oignons, l'ail, les épices et le concentré, 3 minutes.",
        "Verser le vin, l'eau et le bouillon émietté, couvrir et mijoter 1 heure 15 à feu doux.",
        "Disposer par couches les carottes en tronçons, les pommes de terre et la courge en gros morceaux, sans mélanger.",
        "Couvrir et cuire 50 minutes sans remuer, puis ajouter les haricots verts sur le dessus et cuire 15 minutes.",
        "Servir directement dans la cocotte, en plongeant la louche jusqu'au fond."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("sosaties-brochettes-agneau-abricot", "Sosaties, brochettes d'agneau marinées au curry et à l'abricot",
       "Les brochettes du Cap, héritées des cuisiniers malais : de l'agneau mariné une nuit dans une sauce au curry, au vinaigre et à la confiture d'abricots avec des oignons, enfilé avec des abricots et grillé. La marinade réduite sert de sauce.",
       4, 25, 25, ["plat", "four", "monde"],
       ["agneau 700 g | gigot, en cubes", "oignon 2 piece", "ail 3 piece", "curry 6 g", "confiture-abricot 80 g", "vinaigre 4 tbsp",
        "laurier 2 piece", "huile-tournesol 2 tbsp", "abricot 6 piece | ou secs réhydratés", "riz 300 g", "salade 1 piece"],
       ["Faire fondre un oignon émincé dans l'huile avec l'ail et le curry, 5 minutes, puis ajouter la confiture, le vinaigre et le laurier, et laisser refroidir.",
        "Enrober l'agneau de cette marinade et laisser au réfrigérateur au moins 4 heures, idéalement une nuit.",
        "Enfiler l'agneau sur des brochettes en alternant avec l'autre oignon en quartiers et les abricots coupés en deux.",
        "Griller sous le gril du four, 12 minutes, en retournant, jusqu'à ce que la viande soit dorée et rosée à cœur ; faire réduire la marinade 5 minutes ; cuire le riz.",
        "Servir les brochettes avec le riz, la sauce réduite et la salade."],
       rest=240,
       storage="Se gardent 2 jours au réfrigérateur ; la viande marinée crue, 24 heures.")

recipe("romazava-boeuf-epinards-riz", "Romazava, bouillon de bœuf aux brèdes",
       "Le plat national de Madagascar : du bœuf cuit dans un bouillon au gingembre, à l'ail et à la tomate, avec beaucoup de brèdes, des feuilles vertes, qu'on remplace ici par des épinards et du chou chinois. Servi sur du riz avec le bouillon.",
       4, 20, 80, ["plat", "soupe", "mijote", "monde"],
       ["boeuf-paleron 700 g | en cubes", "epinard 400 g", "chou-chinois 300 g", "tomate 3 piece", "oignon 1 piece", "ail 4 piece", "gingembre 25 g",
        "piment 1 g", "eau 1200 ml", "huile-tournesol 2 tbsp", "riz 350 g"],
       ["Dorer le bœuf dans l'huile, 8 minutes, puis ajouter l'oignon émincé, l'ail et le gingembre écrasés, 3 minutes.",
        "Ajouter les tomates en quartiers et l'eau, et mijoter 1 heure à couvert, jusqu'à ce que la viande soit tendre.",
        "Ajouter le chou chinois émincé et cuire 8 minutes, puis les épinards, 4 minutes ; saler et ajouter le piment.",
        "Cuire le riz.",
        "Servir le riz dans des assiettes creuses, avec la viande, les feuilles et le bouillon versé dessus."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("cachupa-mais-haricots-saucisse", "Cachupa, ragoût cap-verdien de maïs, haricots et saucisse",
       "Le plat national du Cap-Vert : un ragoût longuement mijoté de maïs et de haricots avec de la saucisse fumée, du chorizo, du chou, de la patate douce et du manioc, qui se mange le soir puis frit avec un œuf au petit-déjeuner du lendemain.",
       6, 30, 90, ["plat", "mijote", "monde", "batch-cooking"],
       ["mais 400 g | égoutté", "haricot-rouge 400 g | égouttés", "saucisse-fumee 1 piece", "chorizo 120 g", "chou-vert 400 g", "patate-douce 400 g",
        "manioc 400 g", "oignon 2 piece", "ail 3 piece", "tomate 2 piece", "laurier 2 piece", "bouillon-boeuf 1 piece", "eau 1500 ml",
        "huile-olive 3 tbsp"],
       ["Faire revenir les oignons, l'ail et les tomates hachés dans l'huile, 8 minutes, avec le chorizo en rondelles.",
        "Ajouter l'eau, le bouillon, le laurier, la saucisse entière et le manioc épluché en morceaux, et cuire 40 minutes.",
        "Ajouter la patate douce en gros cubes et le chou en lanières, et cuire 25 minutes.",
        "Ajouter le maïs et les haricots et mijoter 20 minutes, jusqu'à ce que le ragoût soit épais.",
        "Couper la saucisse en tranches et servir ; le lendemain, faire revenir les restes à la poêle avec un œuf au plat."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleure le lendemain.")

# --- Petits-déjeuners ------------------------------------------------------------------------------

recipe("rolex-chapati-omelette-ouganda", "Rolex ougandais, chapati roulé à l'omelette",
       "Le petit-déjeuner des rues de Kampala, dont le nom vient de « rolled eggs » : un chapati maison garni d'une omelette au chou, à la tomate et à l'oignon, roulé serré.",
       4, 30, 25, ["petit-dejeuner", "sale", "poele", "monde"],
       ["farine 250 g", "eau 140 ml | tiède", "huile-tournesol 4 tbsp", "sel 3 g", "oeuf 6 piece", "chou-vert 150 g", "tomate 2 piece",
        "oignon 1 piece", "piment 1 g"],
       ["Pétrir la farine, le sel, deux cuillerées d'huile et l'eau 5 minutes, jusqu'à une pâte souple, et la laisser reposer 15 minutes.",
        "Diviser en quatre, étaler finement et cuire chaque chapati dans une poêle sèche, 1 minute 30 de chaque côté, jusqu'à ce qu'il soit tacheté de brun.",
        "Battre les œufs avec le chou émincé très finement, la tomate et l'oignon en petits dés, le piment et du sel.",
        "Cuire un quart de l'omelette dans un peu d'huile, 2 minutes, poser un chapati dessus, retourner et cuire 1 minute ; recommencer.",
        "Rouler serré, omelette à l'intérieur, et couper en deux."],
       rest=15,
       storage="Les chapatis se gardent 2 jours ; l'omelette, au moment.")

recipe("ndambe-haricots-tomate-pain", "Ndambé, haricots en sauce tomate dans le pain",
       "Le petit-déjeuner populaire de Dakar : des haricots mijotés dans une sauce tomate à l'oignon et au piment, servis dans un morceau de baguette. Les haricots blancs remplacent les niébés d'origine.",
       4, 10, 30, ["petit-dejeuner", "sale", "mijote", "monde", "economique"],
       ["haricot-blanc 500 g | égouttés", "oignon 2 piece", "ail 2 piece", "concentre-tomate 40 g", "tomate-concassee 200 g", "piment 2 g",
        "laurier 1 piece", "huile-tournesol 3 tbsp", "eau 200 ml", "pain 400 g | une baguette"],
       ["Faire fondre les oignons émincés dans l'huile, 10 minutes, jusqu'à ce qu'ils soient dorés.",
        "Ajouter l'ail, le concentré et le piment, et cuire 2 minutes.",
        "Ajouter les tomates, l'eau et le laurier, puis les haricots, et mijoter 15 minutes.",
        "Écraser grossièrement une partie des haricots pour épaissir la sauce, et saler.",
        "Ouvrir la baguette en quatre morceaux et les garnir généreusement de ndambé."],
       storage="Le ndambé se garde 3 jours au réfrigérateur.")

# --- Desserts -------------------------------------------------------------------------------------

recipe("malva-pudding-abricot-sauce-creme", "Malva pudding, gâteau à l'abricot et sa sauce à la crème",
       "Le dessert du dimanche en Afrique du Sud : un gâteau spongieux à la confiture d'abricots, cuit au four puis arrosé dès la sortie d'une sauce chaude au beurre, au sucre et à la crème, qu'il boit entièrement.",
       8, 20, 40, ["dessert", "four", "monde"],
       ["farine 150 g", "sucre 250 g | dont 100 g pour la sauce", "oeuf 1 piece", "confiture-abricot 60 g", "beurre 90 g | dont 60 g pour la sauce",
        "lait 120 ml", "vinaigre 1 tsp", "levure-chimique 6 g", "creme-liquide 20 cl", "eau 60 ml", "extrait-vanille 1 tsp"],
       ["Préchauffer le four à 180 °C et beurrer un plat.",
        "Fouetter l'œuf et une partie du sucre jusqu'à ce que le mélange blanchisse, puis ajouter la confiture, une partie du beurre fondu, le lait et le vinaigre.",
        "Incorporer la farine et la levure, verser dans le plat et cuire 35 à 40 minutes, jusqu'à ce que le dessus soit bien brun.",
        "Pendant ce temps, chauffer la crème avec le reste du beurre et du sucre, l'eau et la vanille, jusqu'à ce que le sucre fonde.",
        "Piquer le gâteau chaud partout et l'arroser lentement de sauce chaude ; servir tiède."],
       storage="Se garde 3 jours au réfrigérateur ; réchauffer avant de servir.")

recipe("bolo-mandioca-gateau-manioc-coco", "Bolo de mandioca, gâteau de manioc à la noix de coco",
       "Le gâteau du Mozambique et de l'Angola, venu des cuisines lusophones : du manioc frais râpé mélangé à la noix de coco, au lait de coco, aux œufs et au sucre, cuit jusqu'à être doré dessus et fondant comme un flan à l'intérieur.",
       8, 25, 55, ["dessert", "four", "monde"],
       ["manioc 600 g", "noix-coco-rapee 60 g", "lait-coco 200 ml", "oeuf 3 piece", "sucre 180 g", "beurre 50 g | fondu", "sel 1 g",
        "extrait-vanille 1 tsp"],
       ["Préchauffer le four à 180 °C et beurrer un moule.",
        "Éplucher le manioc, retirer la fibre centrale et le râper finement, puis le presser dans un torchon pour en extraire le jus.",
        "Fouetter les œufs avec le sucre, puis ajouter le lait de coco, le beurre fondu, la vanille et le sel.",
        "Incorporer le manioc et la noix de coco, verser dans le moule et cuire 50 à 55 minutes, jusqu'à ce que le dessus soit bien doré.",
        "Laisser refroidir complètement avant de démouler et de couper en carrés."],
       storage="Se garde 3 jours au réfrigérateur.")
recipe("mandazi-beignets-coco", "Mandazi, beignets au lait de coco",
       "Les beignets du goûter et du petit-déjeuner sur la côte swahilie : une pâte levée au lait de coco parfumée à la cannelle et au zeste de citron, découpée en triangles et frite jusqu'à gonfler et dorer.",
       8, 25, 20, ["dessert", "poele", "monde"],
       ["farine 400 g", "lait-coco 200 ml", "sucre 70 g", "levure-boulangere 7 g | sèche", "oeuf 1 piece", "cannelle 2 g", "citron 1 piece | le zeste",
        "sel 2 g", "huile-tournesol 200 ml", "sucre-glace 20 g"],
       ["Tiédir le lait de coco, y délayer la levure avec une pincée de sucre et laisser mousser 5 minutes.",
        "Mélanger la farine, le reste du sucre, la cannelle, le zeste et le sel, ajouter le lait de coco et l'œuf, et pétrir 8 minutes jusqu'à une pâte lisse.",
        "Laisser lever 1 heure, jusqu'à ce que la pâte double de volume.",
        "Étaler sur 1 cm, découper en triangles et les frire dans l'huile chaude, 2 minutes de chaque côté, jusqu'à ce qu'ils gonflent et dorent.",
        "Égoutter sur du papier absorbant et saupoudrer de sucre glace."],
       rest=60,
       storage="Se gardent 2 jours dans une boîte ; réchauffer au four.")

recipe("thiakry-semoule-yaourt-raisins", "Thiakry, semoule au yaourt et aux raisins",
       "Le dessert frais du Sénégal : des grains cuits à la vapeur mélangés à un lait caillé sucré et vanillé, avec des raisins secs et de la noix de coco. La semoule de blé remplace ici le mil, et le yaourt le lait caillé.",
       6, 15, 10, ["dessert", "monde"],
       ["semoule 200 g", "eau 220 ml", "beurre 15 g", "yaourt 4 piece", "lait-concentre-sucre 150 g", "lait 100 ml", "extrait-vanille 1 tsp",
        "muscade 1 g", "raisin-sec 50 g", "noix-coco-rapee 20 g"],
       ["Verser l'eau bouillante sur la semoule, couvrir 5 minutes, puis l'égrener avec le beurre et laisser refroidir.",
        "Faire gonfler les raisins 10 minutes dans de l'eau chaude et les égoutter.",
        "Fouetter les yaourts avec le lait concentré, le lait, la vanille et la muscade.",
        "Mélanger la semoule froide avec la crème au yaourt et les raisins.",
        "Réfrigérer au moins 1 heure et servir parsemé de noix de coco."],
       rest=60,
       storage="Se garde 2 jours au réfrigérateur.")
