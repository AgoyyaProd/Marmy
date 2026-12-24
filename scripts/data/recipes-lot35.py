# Trente-cinquième lot de recettes originales — exécuté par scripts/generate-recipes-lot35.py.
# Recettes du monde (tag « monde »), pour les cuisines peu présentes dans le catalogue : Corée,
# Japon, Asie du Sud-Est, Amérique latine, Afrique, Réunion, Europe centrale et du Nord, Espagne.
# Comparées au catalogue : pad thaï, bò bún, satay, rougail, goulash, jambalaya, paella, mafé et
# yassa existent déjà. Quand un ingrédient d'origine manque au catalogue (gochujang, mirin,
# dashi, citronnelle, berbéré, huile de palme…), la recette le dit et propose ce qui s'en
# approche ; aucune ne prétend être la version d'origine.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Corée -------------------------------------------------------------------------------------

recipe("bulgogi-boeuf-riz-concombre", "Bulgogi de bœuf, riz et concombre au vinaigre",
       "Le bœuf mariné coréen : de fines lamelles marinées au soja, à la poire râpée, à l'ail et au sésame, saisies très vite à la poêle. Servi avec du riz et un concombre croquant au vinaigre.",
       4, 25, 15, ["plat", "poele", "monde"],
       ["boeuf-rumsteck 600 g | en lamelles très fines", "poire 1 piece | râpée", "sauce-soja 5 tbsp", "sucre 20 g", "ail 3 piece",
        "gingembre 10 g", "huile-sesame 1 tbsp", "oignon 1 piece", "ciboulette 10 g", "graine-sesame 10 g", "riz-rond 300 g",
        "concombre 1 piece", "vinaigre 2 tbsp"],
       ["Mélanger la poire râpée, la sauce soja, le sucre, l'ail et le gingembre râpés et l'huile de sésame.",
        "Y mettre le bœuf et l'oignon émincé, et laisser mariner 20 minutes.",
        "Cuire le riz selon le paquet ; pendant ce temps, trancher finement le concombre et l'arroser du vinaigre avec une pincée de sel.",
        "Saisir le bœuf égoutté par petites quantités dans une poêle très chaude, 2 à 3 minutes, jusqu'à ce qu'il soit doré et la marinade réduite.",
        "Parsemer de ciboulette et de sésame, et servir sur le riz avec le concombre."],
       storage="Le bœuf cru mariné se garde 24 heures au réfrigérateur ; cuit, 2 jours.")

recipe("ragout-tofu-porc-miso-coreen", "Ragoût coréen au tofu, porc et miso",
       "Inspiré du doenjang jjigae, le ragoût coréen à la pâte de soja : ici avec du miso, plus facile à trouver. Tofu, poitrine de porc, courgette et champignons mijotés dans un bouillon relevé, servis avec du riz.",
       4, 15, 25, ["plat", "mijote", "monde"],
       ["tofu 400 g | ferme", "porc-poitrine 150 g | en fines lanières", "courgette 1 piece", "champignon 150 g", "oignon 1 piece",
        "ail 2 piece", "miso 50 g", "eau 800 ml", "piment 1 g ?", "ciboulette 10 g", "riz-rond 300 g"],
       ["Cuire le riz selon le paquet.",
        "Faire revenir le porc 4 minutes dans une cocotte, jusqu'à ce qu'il soit doré.",
        "Ajouter l'oignon et l'ail émincés, puis l'eau, et délayer le miso dans le bouillon.",
        "Ajouter la courgette en demi-rondelles, les champignons et le piment, et cuire 10 minutes à frémissement.",
        "Ajouter le tofu en cubes et cuire encore 5 minutes à feu doux, sans faire bouillir.",
        "Parsemer de ciboulette et servir bien chaud avec le riz."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer sans faire bouillir.")

# --- Japon -------------------------------------------------------------------------------------

recipe("gyudon-boeuf-oignons", "Gyudon, bol de riz au bœuf et aux oignons",
       "Le bol de riz japonais du quotidien : du bœuf émincé et des oignons mijotés quelques minutes dans un bouillon sucré-salé au soja et au gingembre. Le vin blanc remplace ici le mirin et le saké.",
       4, 10, 20, ["plat", "poele", "monde", "economique"],
       ["boeuf-rumsteck 500 g | émincé très finement", "oignon 2 piece", "sauce-soja 4 tbsp", "sucre 25 g", "vin-blanc 50 ml",
        "eau 200 ml", "gingembre 10 g", "riz-rond 320 g", "oeuf 4 piece ?", "graine-sesame 5 g ?"],
       ["Cuire le riz selon le paquet.",
        "Porter l'eau, la sauce soja, le sucre, le vin blanc et le gingembre râpé à frémissement dans une sauteuse.",
        "Ajouter les oignons émincés et cuire 8 minutes, jusqu'à ce qu'ils soient tendres.",
        "Ajouter le bœuf en l'étalant bien et cuire 3 minutes à feu moyen, jusqu'à ce qu'il ne soit plus rose.",
        "Répartir le riz dans des bols, couvrir de bœuf et d'oignons avec un peu de jus, et ajouter un œuf poché ou mollet si on aime."],
       storage="Se garde 2 jours au réfrigérateur, la garniture à part du riz.")

recipe("poulet-karaage-riz-chou", "Poulet karaage, riz et chou au sésame",
       "Le poulet frit japonais : des morceaux de haut de cuisse marinés au soja, à l'ail et au gingembre, enrobés de fécule et frits dans un fond d'huile, jusqu'à ce qu'ils soient très croustillants.",
       4, 25, 20, ["plat", "poele", "monde"],
       ["poulet-haut-cuisse 700 g | désossés, en morceaux", "sauce-soja 3 tbsp", "ail 2 piece", "gingembre 15 g", "fecule-mais 60 g",
        "huile-tournesol 100 ml | pour frire en fond de poêle", "riz-rond 300 g", "chou-vert 300 g | émincé très finement", "vinaigre 1 tbsp",
        "huile-sesame 1 tbsp", "citron 1 piece | en quartiers", "mayonnaise 40 g ?"],
       ["Mélanger le poulet avec la sauce soja, l'ail et le gingembre râpés, et laisser mariner 15 minutes.",
        "Cuire le riz selon le paquet ; mélanger le chou avec le vinaigre, l'huile de sésame et une pincée de sel.",
        "Égoutter le poulet et l'enrober de fécule.",
        "Chauffer l'huile sur 5 mm dans une grande poêle et frire les morceaux en deux fois, 5 à 6 minutes en les retournant, jusqu'à ce qu'ils soient dorés et cuits à cœur.",
        "Égoutter sur du papier absorbant et servir avec le riz, le chou, les quartiers de citron et la mayonnaise."],
       storage="Meilleur tout juste frit ; se garde 2 jours au réfrigérateur et se recroustille 8 minutes au four chaud.")

recipe("okonomiyaki-chou-porc", "Okonomiyaki au chou et au porc",
       "La galette japonaise d'Osaka : une pâte aux œufs pleine de chou émincé, cuite à la poêle avec des tranches de poitrine de porc. Nappée d'une sauce au ketchup et au soja, et de mayonnaise.",
       4, 20, 25, ["plat", "poele", "monde", "economique"],
       ["farine 150 g", "eau 120 ml", "oeuf 4 piece", "chou-vert 400 g | émincé finement", "ciboulette 15 g",
        "porc-poitrine 200 g | en tranches fines", "huile-tournesol 2 tbsp", "ketchup 40 g", "sauce-soja 1 tbsp",
        "sauce-huitre 1 tbsp", "sucre 5 g", "mayonnaise 40 g", "graine-sesame 5 g ?"],
       ["Fouetter la farine, l'eau et les œufs, puis incorporer le chou et la ciboulette ciselée.",
        "Mélanger le ketchup, la sauce soja, la sauce huître et le sucre pour la sauce.",
        "Chauffer un peu d'huile dans une poêle, verser la moitié de la pâte en galette épaisse et poser des tranches de porc dessus.",
        "Cuire 6 minutes à feu moyen, retourner et cuire encore 6 minutes côté porc, jusqu'à ce que le porc soit croustillant et la galette cuite au centre.",
        "Recommencer avec le reste de pâte, puis napper de sauce et de mayonnaise, et parsemer de sésame."],
       storage="Se garde 2 jours au réfrigérateur ; réchauffer à la poêle.")

recipe("curry-japonais-poulet-legumes", "Curry japonais au poulet, carottes et pommes de terre",
       "Le kare raisu, curry doux et épais des cantines japonaises : un roux au beurre et au curry, une pomme râpée pour la douceur, du poulet, des carottes et des pommes de terre, servis sur du riz.",
       4, 20, 35, ["plat", "mijote", "monde", "batch-cooking"],
       ["poulet-haut-cuisse 600 g | désossés, en morceaux", "oignon 2 piece", "carotte 2 piece", "pomme-de-terre 400 g",
        "pomme 1 piece | râpée", "beurre 40 g", "farine 40 g", "curry 10 g", "sauce-soja 1 tbsp", "miel 10 g", "ketchup 15 g",
        "bouillon-volaille 1 piece", "eau 800 ml", "riz-rond 320 g"],
       ["Faire revenir le poulet et les oignons émincés 6 minutes dans une cocotte avec un peu d'huile.",
        "Ajouter les carottes et les pommes de terre en morceaux, l'eau et le bouillon émietté, et cuire 20 minutes à frémissement.",
        "Pendant ce temps, faire fondre le beurre dans une petite casserole, ajouter la farine et le curry et cuire 3 minutes en remuant, jusqu'à un roux brun clair.",
        "Cuire le riz selon le paquet.",
        "Délayer le roux avec une louche de bouillon, le verser dans la cocotte avec la pomme râpée, la sauce soja, le miel et le ketchup, et cuire 8 minutes en remuant, jusqu'à ce que la sauce soit épaisse et brillante.",
        "Servir sur le riz."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

# --- Asie du Sud-Est -----------------------------------------------------------------------------

recipe("larb-poulet-herbes-riz", "Larb de poulet aux herbes, riz jasmin",
       "La salade tiède du Laos et du nord de la Thaïlande : du poulet haché au couteau, cuit puis assaisonné de nuoc-mâm, de citron vert, d'oignon rouge, de menthe et de coriandre. Servi avec du riz et des feuilles de salade.",
       4, 20, 15, ["plat", "poele", "monde"],
       ["poulet-filet 600 g | haché au couteau", "nuoc-mam 3 tbsp", "jus-citron-vert 4 tbsp", "sucre 5 g", "oignon-rouge 1 piece",
        "menthe 15 g", "coriandre 15 g", "piment 1 g ?", "riz-jasmin 300 g", "salade 1 piece", "concombre 1 piece"],
       ["Cuire le riz selon le paquet.",
        "Cuire le poulet dans une poêle avec un fond d'eau, 6 à 8 minutes en l'émiettant, jusqu'à ce qu'il soit cuit et que l'eau soit évaporée.",
        "Hors du feu, ajouter le nuoc-mâm, le jus de citron vert, le sucre et le piment, et mélanger.",
        "Ajouter l'oignon rouge émincé très finement, la menthe et la coriandre ciselées.",
        "Servir tiède avec le riz, les feuilles de salade et le concombre en bâtonnets."],
       storage="Se garde 1 jour au réfrigérateur, les herbes ajoutées au moment de servir.")

recipe("nasi-goreng-poulet-oeuf", "Nasi goreng au poulet et à l'œuf",
       "Le riz sauté indonésien : du riz de la veille sauté avec du poulet, des échalotes et de l'ail, laqué au soja sucré, et servi avec un œuf au plat, du concombre et de la tomate.",
       4, 15, 15, ["plat", "poele", "monde", "anti-gaspi"],
       ["riz-jasmin 300 g | cuit la veille", "poulet-filet 400 g | en petits dés", "echalote 3 piece", "ail 2 piece",
        "sauce-soja 4 tbsp", "sucre-roux 20 g", "piment 1 g ?", "huile-tournesol 2 tbsp", "oeuf 4 piece", "concombre 1 piece",
        "tomate 2 piece"],
       ["Mélanger la sauce soja et le sucre roux jusqu'à ce qu'il fonde : c'est le soja sucré.",
        "Faire revenir les échalotes et l'ail émincés 2 minutes dans l'huile, dans un wok ou une grande poêle.",
        "Ajouter le poulet et le piment, et sauter 5 minutes, jusqu'à ce que le poulet soit doré.",
        "Ajouter le riz bien égrené et le soja sucré, et sauter 4 minutes à feu vif, jusqu'à ce que le riz soit chaud et laqué.",
        "Cuire les œufs au plat à part et servir chaque assiette avec un œuf, du concombre et de la tomate en tranches."],
       storage="Se garde 1 jour au réfrigérateur ; réchauffer à la poêle bien chaude.")

recipe("boeuf-lok-lak-riz-salade", "Bœuf lok lak, riz et sauce au poivre citron vert",
       "Le sauté de bœuf cambodgien : des cubes de bœuf marinés à la sauce huître et au soja, saisis à feu vif, servis sur une salade de tomates et d'oignon rouge, avec une sauce au poivre et au citron vert.",
       4, 20, 15, ["plat", "poele", "monde"],
       ["boeuf-rumsteck 600 g | en cubes", "sauce-huitre 2 tbsp", "sauce-soja 2 tbsp", "sucre 10 g", "ail 3 piece",
        "huile-tournesol 2 tbsp", "riz-jasmin 300 g", "salade 1 piece", "tomate 3 piece", "oignon-rouge 1 piece",
        "jus-citron-vert 4 tbsp", "poivre 3 g | concassé"],
       ["Mariner le bœuf avec la sauce huître, la sauce soja, la moitié du sucre et l'ail haché, 15 minutes.",
        "Cuire le riz selon le paquet.",
        "Mélanger le jus de citron vert, le poivre concassé, le reste du sucre et une pincée de sel pour la sauce.",
        "Saisir le bœuf dans l'huile très chaude, 3 à 4 minutes en remuant, jusqu'à ce qu'il soit doré dehors et rosé dedans.",
        "Dresser la salade, les tomates et l'oignon rouge en tranches, poser le bœuf dessus et servir avec le riz et la sauce à part."],
       storage="Se garde 2 jours au réfrigérateur, le bœuf à part de la salade.")

# --- Amérique latine ------------------------------------------------------------------------------

recipe("poulet-brasa-peruvien-pommes-de-terre", "Poulet à la péruvienne, pommes de terre au four et sauce verte",
       "Inspiré du pollo a la brasa : des hauts de cuisse marinés au cumin, au paprika, à l'ail, au soja et au citron vert, rôtis au four avec des pommes de terre. Avec une sauce verte à la coriandre et au piment.",
       4, 20, 45, ["plat", "four", "monde"],
       ["poulet-haut-cuisse 1000 g | avec la peau", "ail 4 piece", "cumin 3 g", "paprika 4 g", "sauce-soja 2 tbsp",
        "jus-citron-vert 3 tbsp", "huile-olive 3 tbsp", "pomme-de-terre 900 g", "coriandre 20 g", "mayonnaise 60 g",
        "yaourt 1 piece | nature", "piment 1 g ?", "salade 1 piece"],
       ["Mélanger l'ail râpé, le cumin, le paprika, la sauce soja, la moitié du jus de citron vert et la moitié de l'huile, et en enrober le poulet ; laisser mariner 15 minutes.",
        "Préchauffer le four à 210 °C et couper les pommes de terre en quartiers, mélangées au reste d'huile et salées.",
        "Poser le poulet et les pommes de terre sur une grande plaque et rôtir 40 à 45 minutes, jusqu'à ce que la peau soit dorée et le jus clair.",
        "Mixer la coriandre avec la mayonnaise, le yaourt, le reste du jus de citron vert et le piment.",
        "Servir le poulet et les pommes de terre avec la sauce verte et la salade."],
       storage="Se garde 3 jours au réfrigérateur, la sauce à part.")

recipe("arroz-con-pollo-coriandre-biere", "Arroz con pollo à la coriandre et à la bière",
       "Le riz au poulet du Pérou, vert de coriandre : le poulet doré, puis le riz cuit dans un bouillon à la bière et à la coriandre mixée, avec des petits pois, du poivron et des carottes.",
       4, 20, 40, ["plat", "mijote", "monde", "batch-cooking"],
       ["poulet-haut-cuisse 800 g | désossés", "riz 350 g | long", "coriandre 30 g", "biere 250 ml | blonde", "bouillon-volaille 1 piece",
        "eau 450 ml", "oignon 1 piece", "ail 3 piece", "poivron 1 piece", "carotte 1 piece", "petit-pois 150 g | surgelés",
        "cumin 2 g", "huile-olive 2 tbsp"],
       ["Dorer le poulet salé dans l'huile, 5 minutes de chaque côté, dans une grande cocotte, puis le réserver.",
        "Faire revenir l'oignon, l'ail, le poivron et la carotte en dés 5 minutes dans la même cocotte.",
        "Mixer la coriandre avec la bière, puis verser dans la cocotte avec l'eau, le bouillon émietté et le cumin.",
        "Ajouter le riz et remettre le poulet, porter à ébullition puis couvrir et cuire 18 minutes à feu doux.",
        "Ajouter les petits pois, couvrir et cuire encore 5 minutes, jusqu'à ce que le riz ait absorbé le liquide ; laisser reposer 5 minutes avant de servir."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("empanadas-boeuf-argentines", "Empanadas de bœuf à l'argentine",
       "Des chaussons dorés au four, garnis de bœuf haché, d'oignon, de poivron, d'œuf dur et d'olives, parfumés au cumin et au paprika. La pâte brisée peut être achetée ou faite maison.",
       4, 35, 25, ["plat", "four", "monde"],
       ["pate-brisee 2 piece | ou maison", "boeuf-hache 400 g", "oignon 2 piece", "poivron 1 piece", "oeuf 3 piece | dont 1 pour dorer",
        "olive 50 g | vertes, dénoyautées", "cumin 3 g", "paprika 3 g", "huile-olive 1 tbsp", "salade 1 piece"],
       ["Cuire 2 œufs 10 minutes dans l'eau bouillante, les refroidir et les écaler.",
        "Faire fondre l'oignon et le poivron en petits dés dans l'huile, 8 minutes.",
        "Ajouter le bœuf, le cumin et le paprika, et cuire 6 minutes en émiettant, jusqu'à ce que le bœuf soit doré ; saler et laisser tiédir.",
        "Préchauffer le four à 200 °C et découper des disques de 12 cm dans la pâte.",
        "Garnir chaque disque de farce, d'œuf dur haché et d'olives, replier et souder les bords en les pinçant.",
        "Dorer à l'œuf battu et cuire 20 à 25 minutes, jusqu'à ce que les empanadas soient bien dorées ; servir avec la salade."],
       storage="Se gardent 3 jours au réfrigérateur et 2 mois au congélateur, crues ou cuites.")

recipe("picadillo-cubain-riz", "Picadillo cubain, riz blanc",
       "Le bœuf haché mijoté de Cuba, à la tomate, aux olives et aux raisins secs, sucré-salé et parfumé au cumin. Servi avec du riz blanc.",
       4, 15, 30, ["plat", "mijote", "monde", "economique", "batch-cooking"],
       ["boeuf-hache 600 g", "oignon 1 piece", "poivron 1 piece", "ail 3 piece", "tomate-concassee 400 g", "olive 60 g | vertes",
        "raisin-sec 40 g", "cumin 3 g", "laurier 1 piece", "vin-blanc 100 ml ?", "huile-olive 1 tbsp", "riz 300 g"],
       ["Faire revenir l'oignon, le poivron et l'ail hachés dans l'huile, 6 minutes.",
        "Ajouter le bœuf et le cumin, et cuire 6 minutes en émiettant, jusqu'à ce qu'il soit doré.",
        "Verser le vin blanc et laisser réduire 2 minutes.",
        "Ajouter les tomates, les olives en rondelles, les raisins secs et le laurier, et mijoter 20 minutes à feu doux.",
        "Cuire le riz selon le paquet et servir avec le picadillo."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("moqueca-cabillaud-coco", "Moqueca de cabillaud au lait de coco",
       "Le ragoût de poisson brésilien : du cabillaud mariné au citron vert, mijoté en cocotte avec des tomates, des poivrons, de l'oignon et du lait de coco, et fini à la coriandre. Ici sans huile de palme.",
       4, 20, 25, ["plat", "mijote", "monde"],
       ["cabillaud 700 g | en gros morceaux", "jus-citron-vert 2 tbsp", "ail 2 piece", "oignon 1 piece", "poivron 2 piece",
        "tomate 3 piece", "lait-coco 400 ml", "paprika 3 g", "piment 1 g ?", "coriandre 20 g", "huile-olive 2 tbsp", "riz 300 g"],
       ["Mariner le cabillaud avec le jus de citron vert, l'ail râpé et une pincée de sel, 15 minutes.",
        "Cuire le riz selon le paquet.",
        "Faire revenir l'oignon et les poivrons en lanières dans l'huile, 6 minutes, puis ajouter les tomates en dés et le paprika et cuire 5 minutes.",
        "Verser le lait de coco et le piment, et porter à frémissement.",
        "Poser le poisson dans la sauce, couvrir et cuire 8 minutes à feu doux, jusqu'à ce qu'il s'effeuille.",
        "Parsemer de coriandre et servir avec le riz."],
       storage="Se garde 2 jours au réfrigérateur.")

# --- Afrique ------------------------------------------------------------------------------------

recipe("riz-poisson-legumes-facon-thieboudienne", "Riz au poisson et aux légumes, façon thiéboudienne",
       "Une version simplifiée du plat national sénégalais : le poisson farci d'une pâte persil-ail-piment, mijoté avec du chou, des carottes et de l'aubergine dans une sauce tomate, puis le riz cuit dans ce bouillon.",
       4, 30, 60, ["plat", "mijote", "monde"],
       ["cabillaud 600 g | en 4 pavés épais", "persil 20 g", "ail 4 piece", "piment 1 g", "oignon 2 piece", "concentre-tomate 70 g",
        "huile-tournesol 4 tbsp", "chou-vert 400 g | en quartiers", "carotte 3 piece", "aubergine 1 piece", "eau 1200 ml",
        "riz 400 g", "citron 1 piece ?"],
       ["Piler ou mixer le persil, l'ail et le piment en pâte, saler, et en badigeonner le poisson en le fendant légèrement.",
        "Faire revenir les oignons émincés dans l'huile, 8 minutes, puis ajouter le concentre de tomate et cuire 3 minutes en remuant.",
        "Verser l'eau, ajouter le chou, les carottes et l'aubergine en gros morceaux, et cuire 25 minutes à frémissement.",
        "Ajouter le poisson et cuire 10 minutes, puis retirer le poisson et les légumes, et les garder au chaud.",
        "Mesurer environ deux fois le volume du riz en bouillon dans la cocotte, ajouter le riz rincé, couvrir et cuire 20 minutes à feu doux, jusqu'à ce qu'il ait tout absorbé.",
        "Servir le riz avec le poisson, les légumes et des quartiers de citron."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("bobotie-boeuf-riz-curcuma", "Bobotie, gratin de bœuf épicé d'Afrique du Sud",
       "Le gratin sud-africain : du bœuf haché au curry, aux raisins secs et à la confiture d'abricot, lié au pain trempé dans le lait, sous une couche d'œufs battus dorée au four. Servi avec du riz au curcuma.",
       4, 20, 40, ["plat", "four", "monde", "batch-cooking"],
       ["boeuf-hache 600 g", "oignon 2 piece", "ail 2 piece", "curry 8 g", "pain 60 g | rassis", "lait 250 ml", "oeuf 3 piece",
        "raisin-sec 40 g", "confiture-abricot 30 g", "jus-citron 1 tbsp", "laurier 2 piece", "huile-tournesol 1 tbsp",
        "riz-basmati 300 g", "curcuma 2 g"],
       ["Préchauffer le four à 180 °C et faire tremper le pain dans la moitié du lait.",
        "Faire revenir les oignons et l'ail hachés dans l'huile, 6 minutes, puis ajouter le curry et cuire 1 minute.",
        "Ajouter le bœuf et cuire 6 minutes en émiettant, puis hors du feu ajouter le pain essoré, les raisins secs, la confiture et le jus de citron ; saler.",
        "Tasser dans un plat à gratin et planter les feuilles de laurier.",
        "Battre les œufs avec le reste du lait, verser sur la viande et cuire 30 à 35 minutes, jusqu'à ce que le dessus soit pris et doré.",
        "Pendant ce temps, cuire le riz avec le curcuma et servir avec le bobotie."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

recipe("poulet-piri-piri-riz-tomates", "Poulet piri-piri, riz et tomates",
       "Le poulet pimenté du Mozambique et du Portugal : des hauts de cuisse marinés au piment, au paprika, à l'ail, au citron et au vinaigre, grillés au four. Servi avec du riz et une salade de tomates.",
       4, 15, 40, ["plat", "four", "monde"],
       ["poulet-haut-cuisse 1000 g", "piment 3 g", "paprika 4 g", "ail 4 piece", "jus-citron 3 tbsp", "vinaigre 1 tbsp",
        "huile-olive 3 tbsp", "herbes-provence 2 g", "riz 300 g", "tomate 4 piece", "oignon-rouge 1 piece"],
       ["Mixer le piment, le paprika, l'ail, le jus de citron, le vinaigre, l'huile et les herbes, et saler.",
        "Enrober le poulet de la moitié de la sauce et laisser mariner 20 minutes.",
        "Préchauffer le four à 210 °C et rôtir le poulet 35 à 40 minutes, en l'arrosant à mi-cuisson, jusqu'à ce qu'il soit doré et le jus clair.",
        "Cuire le riz et préparer une salade de tomates et d'oignon rouge en tranches.",
        "Servir le poulet avec le riz, la salade et le reste de sauce à part."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("lentilles-epicees-facon-misir-wat-oeufs", "Lentilles corail épicées façon misir wat, œufs durs",
       "Inspiré du misir wat éthiopien : des lentilles corail longuement mijotées avec beaucoup d'oignon, de l'ail, du gingembre et un mélange d'épices proche du berbéré (paprika, piment, cumin). Servies avec des œufs durs et du riz.",
       4, 15, 40, ["plat", "mijote", "monde", "economique"],
       ["lentille-corail 300 g", "oignon 3 piece", "ail 3 piece", "gingembre 15 g", "concentre-tomate 30 g", "paprika 6 g",
        "piment 1 g", "cumin 2 g", "beurre 30 g", "eau 900 ml", "oeuf 4 piece", "riz 240 g"],
       ["Faire fondre les oignons hachés très finement 15 minutes à feu doux dans le beurre, jusqu'à ce qu'ils soient bruns et fondants.",
        "Ajouter l'ail et le gingembre râpés, les épices et le concentre de tomate, et cuire 2 minutes en remuant.",
        "Ajouter les lentilles rincées et l'eau, et mijoter 25 minutes en remuant de temps en temps, jusqu'à une purée épaisse ; saler.",
        "Pendant ce temps, cuire les œufs 10 minutes et le riz selon le paquet.",
        "Servir les lentilles avec les œufs coupés en deux et le riz."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur, les œufs à part.")

# --- Réunion -----------------------------------------------------------------------------------

recipe("cari-poulet-reunionnais-riz", "Cari de poulet réunionnais, riz",
       "Le cari de La Réunion : du poulet mijoté avec des oignons, des tomates, beaucoup d'ail, du gingembre, du curcuma et du thym, jusqu'à une sauce courte. Servi avec du riz blanc.",
       4, 20, 45, ["plat", "mijote", "monde", "batch-cooking"],
       ["poulet-haut-cuisse 1000 g", "oignon 2 piece", "tomate 4 piece", "ail 5 piece", "gingembre 15 g", "curcuma 4 g", "thym 2 g",
        "huile-tournesol 2 tbsp", "eau 200 ml", "riz 300 g", "piment 1 g ?"],
       ["Piler ou râper l'ail et le gingembre avec une pincée de sel.",
        "Dorer le poulet salé dans l'huile, 8 minutes dans une cocotte, en le retournant.",
        "Ajouter les oignons émincés et cuire 5 minutes, puis l'ail, le gingembre, le curcuma et le thym, et cuire 2 minutes.",
        "Ajouter les tomates en dés et l'eau, couvrir et mijoter 30 minutes à feu doux.",
        "Découvrir et laisser réduire 5 minutes, jusqu'à une sauce courte ; servir avec le riz et le piment à part."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

# --- Europe centrale et du Nord ----------------------------------------------------------------

recipe("boulettes-suedoises-sauce-creme-puree", "Boulettes suédoises sauce crème, purée et gelée de groseille",
       "Les köttbullar : des boulettes de bœuf et de porc à la chapelure, dorées à la poêle et nappées d'une sauce brune à la crème. Servies avec une purée et de la gelée de groseille à la place des airelles.",
       4, 30, 30, ["plat", "poele", "monde"],
       ["boeuf-hache 300 g", "porc 200 g | haché", "chapelure 40 g", "lait 210 ml | dont un peu pour la chapelure", "oeuf 1 piece", "oignon 1 piece",
        "beurre 30 g", "farine 15 g", "bouillon-boeuf 1 piece", "eau 300 ml", "creme 150 ml", "sauce-soja 1 tsp",
        "pomme-de-terre 900 g", "gelee-groseille 60 g"],
       ["Mélanger la chapelure avec un peu de lait, puis ajouter les viandes, l'œuf, l'oignon râpé, le sel et le poivre, et former des boulettes de la taille d'une noix.",
        "Cuire les pommes de terre épluchées 20 minutes à l'eau salée, puis les écraser avec le reste du lait chaud et une noix de beurre.",
        "Dorer les boulettes dans le reste du beurre, 10 minutes à feu moyen en les roulant, jusqu'à ce qu'elles soient cuites à cœur ; les réserver.",
        "Saupoudrer la farine dans la poêle, cuire 1 minute, puis verser l'eau et le bouillon émietté en fouettant.",
        "Ajouter la crème et la sauce soja, laisser épaissir 3 minutes, puis remettre les boulettes 2 minutes dans la sauce.",
        "Servir avec la purée et la gelée de groseille."],
       storage="Se garde 3 jours au réfrigérateur ; les boulettes crues se congèlent 3 mois.")

recipe("paprikash-poulet-spaetzle", "Paprikash de poulet, spaetzle",
       "Le poulet au paprika hongrois : des hauts de cuisse mijotés avec des oignons, des poivrons et beaucoup de paprika doux, et une sauce liée à la crème. Servi avec des spaetzle, proches des nokedli hongrois.",
       4, 15, 40, ["plat", "mijote", "monde"],
       ["poulet-haut-cuisse 900 g | désossés", "oignon 2 piece", "poivron 2 piece", "paprika 10 g | doux", "tomate 2 piece",
        "bouillon-volaille 1 piece", "eau 300 ml", "creme 150 ml", "farine 1 tbsp", "huile-tournesol 2 tbsp", "spaetzle 400 g"],
       ["Dorer le poulet salé dans l'huile, 6 minutes dans une cocotte, puis le réserver.",
        "Faire fondre les oignons émincés 8 minutes dans la même cocotte, puis hors du feu ajouter le paprika et mélanger.",
        "Ajouter les poivrons en lanières, les tomates en dés, l'eau et le bouillon émietté, remettre le poulet et mijoter 25 minutes à couvert.",
        "Mélanger la crème et la farine, verser dans la cocotte et cuire 3 minutes en remuant, jusqu'à ce que la sauce épaississe.",
        "Cuire les spaetzle selon le paquet et servir avec le paprikash."],
       storage="Se garde 3 jours au réfrigérateur et 2 mois au congélateur.")

# --- Espagne -----------------------------------------------------------------------------------

recipe("poulet-ail-ajillo-pommes-de-terre", "Poulet à l'ail à l'espagnole, pommes de terre sautées",
       "Le pollo al ajillo : du poulet doré à l'huile d'olive avec une tête d'ail entière, déglacé au vin blanc avec du laurier, et fini au persil. Servi avec des pommes de terre sautées aux poivrons.",
       4, 20, 40, ["plat", "poele", "monde"],
       ["poulet-haut-cuisse 1000 g", "ail 10 piece | en chemise", "vin-blanc 150 ml", "laurier 2 piece", "persil 15 g",
        "huile-olive 4 tbsp", "pomme-de-terre 800 g", "poivron 1 piece", "oignon 1 piece"],
       ["Dorer le poulet salé dans la moitié de l'huile, 10 minutes dans une grande sauteuse, en le retournant.",
        "Ajouter les gousses d'ail écrasées et le laurier, et cuire 3 minutes, jusqu'à ce que l'ail soit doré.",
        "Verser le vin blanc, couvrir et cuire 20 minutes à feu doux, jusqu'à ce que le poulet soit cuit et la sauce réduite.",
        "Pendant ce temps, sauter les pommes de terre en dés avec l'oignon et le poivron dans le reste d'huile, 20 minutes, jusqu'à ce qu'elles soient dorées et tendres.",
        "Parsemer le poulet de persil et servir avec les pommes de terre."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("lentejas-chorizo-legumes", "Lentejas, lentilles mijotées au chorizo",
       "Le plat familial espagnol : des lentilles vertes mijotées avec du chorizo, des carottes, du poivron, des pommes de terre, de l'ail et du paprika, jusqu'à un ragoût épais.",
       4, 15, 45, ["plat", "mijote", "monde", "economique", "batch-cooking"],
       ["lentille-verte 300 g", "chorizo 150 g", "oignon 1 piece", "carotte 2 piece", "poivron 1 piece", "pomme-de-terre 300 g",
        "ail 2 piece", "paprika 3 g", "laurier 1 piece", "concentre-tomate 20 g", "eau 1200 ml", "huile-olive 1 tbsp"],
       ["Faire revenir le chorizo en rondelles dans l'huile, 3 minutes dans une cocotte.",
        "Ajouter l'oignon, l'ail, la carotte et le poivron en dés, et cuire 6 minutes.",
        "Ajouter le paprika et le concentre de tomate, cuire 1 minute, puis les lentilles rincées, le laurier et l'eau.",
        "Mijoter 25 minutes à couvert, puis ajouter les pommes de terre en dés et cuire encore 20 minutes, jusqu'à ce que les lentilles soient fondantes et le ragoût épais ; saler."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")
