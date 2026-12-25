# Quarante-septième lot de recettes originales — exécuté par scripts/generate-recipes-lot47.py.
# Espagne (tag « monde ») : 24 plats, 1 petit-déjeuner et 5 desserts, pour porter la région de 20 à
# 50 recettes (paella, tortilla, gaspacho, salmorejo, fabada, cocido, lentejas, fideuà, pisto,
# gambas al ajillo, huevos rotos, albóndigas, pollo al chilindrón, pepitoria et arroz al horno
# existent déjà).
# Le bonito frais, les poivrons choriceros, les mousserons, les grelos, le merlu et le requesón
# manquent au catalogue : la recette le dit et propose ce qui s'en approche.
# Aucun nouvel ingrédient.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

# --- Pays basque, Navarre et Cantabrie --------------------------------------------------------

recipe("marmitako-thon-pommes-de-terre-poivrons", "Marmitako, ragoût basque de thon et pommes de terre",
       "Le ragoût des pêcheurs basques, cuit à bord dans la marmite : des pommes de terre cassées en morceaux qui lient le bouillon, des poivrons, de l'oignon et de la tomate au paprika, et du thon ajouté hors du feu. Le thon en conserve remplace ici le bonito frais.",
       4, 20, 40, ["plat", "mijote", "monde", "economique"],
       ["thon-boite 400 g | égoutté", "pomme-de-terre 900 g", "poivron 2 piece", "oignon 2 piece", "ail 3 piece",
        "tomate-concassee 200 g", "paprika 5 g", "piment 1 g", "bouillon-legumes 1 piece", "eau 900 ml", "huile-olive 3 tbsp",
        "persil 15 g"],
       ["Faire fondre les oignons et les poivrons émincés dans l'huile, 10 minutes, jusqu'à ce qu'ils soient tendres.",
        "Ajouter l'ail haché, le paprika, le piment et la tomate, et cuire 3 minutes.",
        "Ajouter les pommes de terre cassées en morceaux irréguliers, l'eau et le bouillon émietté, et mijoter 25 minutes, jusqu'à ce qu'elles s'effritent et épaississent le bouillon.",
        "Hors du feu, ajouter le thon en gros morceaux, couvrir et laisser reposer 5 minutes.",
        "Parsemer de persil et servir."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("bacalao-vizcaina-morue-pommes-de-terre", "Bacalao a la vizcaína, morue à la sauce aux poivrons rouges",
       "Le grand plat de morue de Bilbao : des morceaux de morue dessalée nappés d'une sauce rouge, onctueuse et douce, d'oignons longuement confits, de poivrons et de tomate, servis avec des pommes de terre. Les poivrons rouges et le paprika remplacent les poivrons choriceros séchés.",
       4, 25, 60, ["plat", "mijote", "monde"],
       ["morue 600 g | salée, dessalée 24 h à l'avance en changeant l'eau", "poivron 3 piece | rouges", "oignon 3 piece", "ail 3 piece",
        "tomate-concassee 400 g", "paprika 6 g", "pain 30 g", "huile-olive 5 tbsp", "eau 200 ml", "pomme-de-terre 800 g"],
       ["Faire confire les oignons et les poivrons émincés dans l'huile, 25 minutes à feu doux, avec l'ail et le pain, jusqu'à ce qu'ils soient très fondants.",
        "Ajouter le paprika, la tomate et l'eau, mijoter 15 minutes, puis mixer en une sauce lisse.",
        "Pocher la morue 5 minutes dans l'eau frémissante et l'égoutter ; cuire les pommes de terre 20 minutes à l'eau salée.",
        "Poser la morue dans la sauce, peau dessus, et cuire 10 minutes à feu doux en secouant la cocotte.",
        "Servir avec les pommes de terre."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("porrusalda-poireaux-morue", "Porrusalda, soupe basque de poireaux, pommes de terre et morue",
       "La soupe d'hiver du Pays basque, dont le nom signifie « bouillon de poireaux » : des poireaux, des pommes de terre et des carottes cuits doucement à l'huile d'olive et à l'ail, avec de la morue effeuillée qui en fait un vrai repas.",
       4, 20, 40, ["soupe", "plat", "monde", "economique"],
       ["poireau 4 piece", "pomme-de-terre 600 g", "carotte 2 piece", "morue 350 g | salée, dessalée 24 h à l'avance",
        "ail 2 piece", "huile-olive 3 tbsp", "bouillon-legumes 1 piece", "eau 1500 ml"],
       ["Pocher la morue 5 minutes dans l'eau, l'égoutter et l'effeuiller ; garder l'eau de cuisson.",
        "Faire revenir l'ail émincé dans l'huile, 1 minute, puis les poireaux en tronçons, 8 minutes, sans les colorer.",
        "Ajouter les pommes de terre cassées en morceaux et les carottes en rondelles, l'eau de cuisson et le bouillon.",
        "Mijoter 25 minutes, jusqu'à ce que les pommes de terre commencent à se défaire.",
        "Ajouter la morue, cuire 3 minutes et servir."],
       storage="Se garde 3 jours au réfrigérateur.")

# --- Galice et Asturies -----------------------------------------------------------------------

recipe("empanada-gallega-thon-poivrons", "Empanada gallega, tourte galicienne au thon et aux poivrons",
       "La grande tourte des fêtes de Galice, qu'on coupe en carrés : une pâte levée à l'huile d'olive et au vin blanc, garnie d'oignons et de poivrons confits au paprika, de thon et d'œufs durs. Se mange chaude ou froide.",
       6, 40, 40, ["plat", "four", "monde", "lunch-box"],
       ["farine 450 g", "levure-boulangere 7 g | sèche", "eau 200 ml | tiède", "vin-blanc 50 ml", "huile-olive 6 tbsp", "sel 6 g",
        "thon-boite 400 g | égoutté", "oignon 3 piece", "poivron 2 piece", "tomate-concassee 200 g", "paprika 4 g",
        "oeuf 3 piece | 2 durs pour la garniture, 1 pour dorer", "salade 1 piece"],
       ["Mélanger la farine, le sel, la levure, l'eau, le vin et la moitié de l'huile, pétrir 8 minutes et laisser lever 1 heure.",
        "Faire confire les oignons et les poivrons émincés dans le reste de l'huile, 20 minutes, puis ajouter le paprika et la tomate, 5 minutes, et laisser tiédir.",
        "Mélanger la garniture avec le thon émietté et deux œufs durs hachés ; préchauffer le four à 190 °C.",
        "Étaler la moitié de la pâte sur une plaque, garnir, couvrir de l'autre moitié, souder les bords, percer une cheminée et dorer à l'œuf battu.",
        "Cuire 35 à 40 minutes, jusqu'à ce que la pâte soit bien dorée, et servir avec la salade."],
       rest=60,
       storage="Se garde 3 jours au réfrigérateur.")

recipe("caldo-gallego-haricots-chou-pommes-de-terre", "Caldo gallego, soupe galicienne aux haricots, au chou et au lard",
       "Le bouillon de tous les jours en Galice : des haricots blancs, des pommes de terre et des feuilles vertes cuits longuement avec du lard et un peu de chorizo, jusqu'à ce que le bouillon devienne trouble et nourrissant. Le chou vert remplace les grelos, des fanes de navet.",
       4, 20, 60, ["soupe", "plat", "mijote", "monde", "economique"],
       ["haricot-blanc 500 g | égouttés", "chou-vert 400 g", "pomme-de-terre 600 g", "lardon 200 g", "chorizo 100 g",
        "oignon 1 piece", "ail 2 piece", "laurier 1 piece", "eau 1600 ml"],
       ["Faire revenir les lardons dans une marmite, 5 minutes, puis l'oignon et l'ail hachés, 5 minutes.",
        "Ajouter l'eau, le laurier et le chorizo entier, et cuire 20 minutes.",
        "Ajouter les pommes de terre en morceaux et cuire 15 minutes.",
        "Ajouter le chou en fines lanières et les haricots, et mijoter 20 minutes, jusqu'à ce que le chou soit tendre.",
        "Couper le chorizo en rondelles, le remettre dans la soupe et servir."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur ; meilleur le lendemain.")

# --- Castille, Madrid et Estrémadure ----------------------------------------------------------

recipe("bocadillo-calamares-encornets-aioli", "Bocadillo de calamares, sandwich madrilène aux encornets frits",
       "Le sandwich des bars de la Plaza Mayor : des anneaux d'encornets farinés et frits jusqu'à être dorés, glissés tout chauds dans un pain croustillant avec une mayonnaise à l'ail et du citron. Avec une salade.",
       4, 20, 15, ["plat", "poele", "monde"],
       ["encornet 700 g | en anneaux", "farine 120 g", "huile-tournesol 100 ml | pour la friture", "pain 320 g | 4 petits pains",
        "mayonnaise 60 g", "ail 1 piece", "jus-citron 2 tbsp", "citron 1 piece | en quartiers", "salade 1 piece"],
       ["Sécher soigneusement les encornets dans un torchon et les saler.",
        "Mélanger la mayonnaise avec l'ail pilé et le jus de citron.",
        "Rouler les anneaux dans la farine et secouer l'excédent.",
        "Frire en plusieurs fois dans l'huile chaude, 2 minutes, jusqu'à ce qu'ils soient dorés, puis égoutter sur du papier absorbant.",
        "Garnir les pains ouverts de mayonnaise à l'ail et d'encornets chauds, et servir avec la salade et le citron."],
       storage="Meilleur tout juste fait.")

recipe("sopa-ajo-castellana-jambon-oeuf", "Sopa de ajo, soupe castillane à l'ail, au jambon et à l'œuf",
       "La soupe des bergers de Castille, faite pour ne rien perdre : du pain rassis doré à l'huile avec beaucoup d'ail et du jambon, mouillé de bouillon au paprika, et des œufs pochés directement dans la soupe.",
       4, 15, 25, ["soupe", "plat", "monde", "economique", "anti-gaspi"],
       ["pain 200 g | rassis, en tranches fines", "ail 8 piece", "jambon-cru 120 g", "paprika 6 g", "huile-olive 4 tbsp",
        "bouillon-volaille 1 piece", "eau 1200 ml", "oeuf 6 piece"],
       ["Faire dorer l'ail émincé dans l'huile, 2 minutes, à feu doux, sans le brûler.",
        "Ajouter le jambon en lanières et le pain, et les faire dorer 4 minutes en remuant.",
        "Hors du feu, ajouter le paprika, puis l'eau et le bouillon émietté, et mijoter 15 minutes, jusqu'à ce que le pain se défasse.",
        "Casser les œufs dans la soupe frémissante, couvrir et cuire 4 minutes, jusqu'à ce que les blancs soient pris.",
        "Servir aussitôt."],
       storage="Meilleure tout juste faite ; la soupe sans les œufs se garde 2 jours.")

recipe("migas-extremenas-chorizo-oeufs-raisin", "Migas extremeñas, pain rassis au chorizo et aux lardons, œufs",
       "Le plat des bergers d'Estrémadure : du pain rassis émietté, humidifié la veille, puis revenu longuement à l'huile et à l'ail avec du chorizo, des lardons et du poivron, jusqu'à être doré et croustillant. Servi avec un œuf au plat et du raisin frais, comme là-bas.",
       4, 20, 30, ["plat", "poele", "monde", "economique", "anti-gaspi"],
       ["pain 400 g | rassis", "eau 100 ml", "ail 6 piece", "chorizo 120 g", "lardon 150 g", "poivron 1 piece", "paprika 4 g",
        "huile-olive 4 tbsp", "oeuf 4 piece", "raisin 200 g"],
       ["Couper le pain en tout petits dés, l'arroser d'eau salée, le couvrir d'un torchon humide et laisser reposer au moins 4 heures.",
        "Faire revenir l'ail en chemise, le chorizo en dés, les lardons et le poivron en lanières dans l'huile, 8 minutes, puis les retirer en gardant la graisse.",
        "Ajouter le pain dans la poêle et le cuire 15 minutes à feu moyen en le retournant sans cesse, jusqu'à ce qu'il soit doré et sablonneux.",
        "Remettre la garniture et le paprika, et mélanger 2 minutes ; cuire les œufs au plat.",
        "Servir les migas avec un œuf et du raisin."],
       rest=240,
       storage="Se gardent 2 jours au réfrigérateur ; réchauffer à la poêle.")

recipe("caldereta-agneau-paprika-pommes-de-terre", "Caldereta de cordero, ragoût d'agneau au paprika et au vin blanc",
       "Le ragoût des bergers de Castille et d'Estrémadure : de l'agneau mijoté avec des poivrons, de la tomate, du paprika, du laurier et du vin blanc, lié en fin de cuisson par du pain pilé avec l'ail. Avec des pommes de terre qui cuisent dans la sauce.",
       4, 25, 100, ["plat", "mijote", "monde"],
       ["agneau 700 g | épaule ou collier, en morceaux", "oignon 2 piece", "poivron 2 piece", "ail 4 piece", "tomate 2 piece",
        "paprika 6 g", "vin-blanc 200 ml", "laurier 2 piece", "thym 1 g", "pain 30 g", "eau 400 ml", "huile-olive 3 tbsp",
        "pomme-de-terre 700 g"],
       ["Dorer l'agneau dans l'huile, 10 minutes, puis le retirer ; faire dorer le pain et deux gousses d'ail dans la même huile, 2 minutes, et les réserver.",
        "Faire fondre les oignons et les poivrons émincés, 10 minutes, puis les tomates râpées et le paprika, 5 minutes.",
        "Remettre l'agneau, verser le vin, l'eau, le laurier et le thym, et mijoter 1 heure à couvert.",
        "Ajouter les pommes de terre en morceaux et le pain pilé avec le reste de l'ail, et cuire 25 minutes, jusqu'à ce que la sauce épaississe.",
        "Servir bien chaud."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("huevos-flamenca-chorizo-petits-pois", "Huevos a la flamenca, œufs au four sur tomate, chorizo et petits pois",
       "Le plat sévillan servi dans des cassolettes de terre : une sauce tomate au poivron et au paprika, des petits pois, des asperges, du chorizo et du jambon, sur lesquels on casse les œufs avant de passer au four. Avec du pain pour saucer.",
       4, 20, 30, ["plat", "four", "monde"],
       ["oeuf 8 piece", "tomate-concassee 500 g", "oignon 1 piece", "ail 2 piece", "poivron 1 piece", "chorizo 120 g", "jambon-cru 80 g",
        "petit-pois 250 g", "asperge 200 g", "paprika 3 g", "huile-olive 3 tbsp", "pain 200 g"],
       ["Faire fondre l'oignon, l'ail et le poivron hachés dans l'huile, 8 minutes, avec le chorizo en dés.",
        "Ajouter le paprika et la tomate, et cuire 10 minutes, jusqu'à ce que la sauce épaississe ; préchauffer le four à 200 °C.",
        "Ajouter les petits pois et répartir la sauce dans quatre plats à four, avec les asperges en tronçons et le jambon en lanières.",
        "Casser deux œufs par plat et cuire 10 à 12 minutes, jusqu'à ce que les blancs soient pris et les jaunes encore coulants.",
        "Servir aussitôt avec le pain."],
       storage="La sauce se garde 3 jours ; les œufs, au moment.")

recipe("flamenquin-porc-jambon-fromage-salade", "Flamenquín cordobés, roulés de porc au jambon et au fromage",
       "La spécialité de Cordoue : de fines tranches de porc roulées serré autour de jambon cru et de fromage, panées et dorées jusqu'à ce que le fromage file. Servis avec des pommes de terre rôties et une salade de tomates.",
       4, 30, 35, ["plat", "poele", "monde"],
       ["porc 450 g | filet en tranches très fines", "jambon-cru 100 g", "emmental 80 g | en tranches", "farine 50 g", "oeuf 2 piece",
        "chapelure 80 g", "huile-tournesol 60 ml", "pomme-de-terre 700 g", "salade 1 piece", "tomate 3 piece", "huile-olive 2 tbsp"],
       ["Préchauffer le four à 210 °C et rôtir les pommes de terre en quartiers avec l'huile d'olive, 35 minutes, jusqu'à ce qu'elles soient dorées.",
        "Aplatir les tranches de porc, les garnir de jambon et de fromage, et les rouler serré en longs cylindres.",
        "Passer les roulés dans la farine, l'œuf battu puis la chapelure.",
        "Les dorer dans l'huile chaude, 8 à 10 minutes, en les retournant, jusqu'à ce qu'ils soient bien dorés et cuits à cœur, puis les égoutter.",
        "Couper en tronçons et servir avec les pommes de terre, la salade et les tomates."],
       storage="Se gardent 2 jours au réfrigérateur ; réchauffer au four.")

# --- Andalousie et Murcie ---------------------------------------------------------------------

recipe("carne-en-salsa-boeuf-pommes-de-terre", "Carne en salsa, bœuf mijoté à la tomate et au vin blanc, frites au four",
       "Le ragoût de toutes les maisons andalouses : des cubes de bœuf mijotés dans une sauce à la tomate, au vin blanc, aux carottes et au laurier, jusqu'à ce qu'ils soient fondants. Servi, comme là-bas, avec des frites, ici cuites au four.",
       4, 25, 110, ["plat", "mijote", "monde", "batch-cooking"],
       ["boeuf-paleron 700 g | en cubes", "farine 15 g", "oignon 2 piece", "carotte 2 piece", "ail 3 piece", "tomate-concassee 400 g",
        "vin-blanc 200 ml", "laurier 2 piece", "paprika 3 g", "bouillon-boeuf 1 piece", "eau 300 ml", "huile-olive 5 tbsp",
        "pomme-de-terre 900 g"],
       ["Fariner le bœuf et le dorer dans la moitié de l'huile, 10 minutes, puis le retirer.",
        "Faire fondre l'oignon, les carottes et l'ail hachés, 8 minutes, puis ajouter le paprika et la tomate, 5 minutes.",
        "Remettre le bœuf, verser le vin, l'eau, le bouillon émietté et le laurier, et mijoter 1 heure 30 à couvert, jusqu'à ce qu'il soit fondant.",
        "Pendant ce temps, couper les pommes de terre en frites, les enrober du reste d'huile et les cuire 35 minutes au four à 220 °C, jusqu'à ce qu'elles soient dorées.",
        "Servir le bœuf avec sa sauce et les frites."],
       storage="Le ragoût se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("potaje-vigilia-pois-chiches-morue-epinards", "Potaje de vigilia, pois chiches à la morue et aux épinards",
       "Le ragoût de la semaine sainte, sans viande : des pois chiches mijotés avec des épinards, de la morue effeuillée et une sauce au paprika liée de pain frit et d'ail, servis avec des œufs durs.",
       4, 20, 35, ["plat", "mijote", "monde"],
       ["pois-chiche 600 g | égouttés", "morue 250 g | salée, dessalée 24 h à l'avance", "epinard 400 g", "oeuf 4 piece",
        "oignon 1 piece", "ail 3 piece", "tomate 1 piece", "paprika 5 g", "laurier 1 piece", "pain 30 g", "huile-olive 4 tbsp",
        "eau 800 ml"],
       ["Pocher la morue 5 minutes, l'égoutter et l'effeuiller ; cuire les œufs 10 minutes.",
        "Faire dorer le pain et l'ail dans l'huile, 2 minutes, et les piler ; dans la même huile, faire fondre l'oignon haché et la tomate râpée, 8 minutes.",
        "Ajouter le paprika, l'eau, le laurier et les pois chiches, et mijoter 10 minutes.",
        "Ajouter les épinards, la morue et le pain pilé, et cuire 10 minutes, jusqu'à ce que le bouillon épaississe.",
        "Servir avec les œufs durs coupés en quartiers."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("lomo-adobado-porc-pommes-de-terre-poivrons", "Lomo adobado, porc mariné au paprika et à l'ail, pommes de terre et poivrons",
       "Le porc mariné des campagnes andalouses : des tranches de filet longuement marinées dans l'adobo, un mélange de paprika, d'ail, de thym, de cumin et de vinaigre, puis saisies et servies avec des pommes de terre et des poivrons poêlés.",
       4, 20, 30, ["plat", "poele", "monde"],
       ["porc 700 g | filet en tranches épaisses", "paprika 8 g", "ail 4 piece", "thym 1 g", "cumin 1 g", "vinaigre 2 tbsp",
        "huile-olive 4 tbsp", "pomme-de-terre 800 g", "poivron 2 piece", "oignon 1 piece"],
       ["Piler l'ail avec le paprika, le thym, le cumin, le vinaigre, la moitié de l'huile et du sel, en enrober le porc et laisser mariner au moins 2 heures au réfrigérateur.",
        "Cuire les pommes de terre en rondelles épaisses dans le reste d'huile, 20 minutes à couvert, avec l'oignon et les poivrons émincés, jusqu'à ce qu'elles soient tendres et dorées.",
        "Saisir les tranches de porc dans une poêle très chaude, 3 minutes de chaque côté, jusqu'à ce qu'elles soient cuites à cœur.",
        "Déglacer la poêle avec un peu d'eau pour récupérer les sucs.",
        "Servir le porc nappé de son jus avec les pommes de terre."],
       rest=120,
       storage="Se garde 3 jours au réfrigérateur ; le porc mariné cru, 48 heures.")

recipe("pinchos-morunos-poulet-pommes-de-terre", "Pinchos morunos, brochettes de poulet aux épices, pommes de terre et salade",
       "Les brochettes d'Andalousie héritées de la cuisine maure : des cubes de poulet marinés au paprika, au cumin, au curcuma, à l'ail et au citron, grillés et servis avec des pommes de terre rôties et une salade de tomates à l'oignon rouge.",
       4, 25, 35, ["plat", "four", "monde"],
       ["poulet-haut-cuisse 700 g | désossés, en cubes", "paprika 6 g", "cumin 3 g", "curcuma 1 g", "thym 1 g", "ail 3 piece",
        "jus-citron 2 tbsp", "huile-olive 4 tbsp", "pomme-de-terre 800 g", "salade 1 piece", "tomate 2 piece", "oignon-rouge 1 piece"],
       ["Mélanger les épices, l'ail pilé, le jus de citron, la moitié de l'huile et du sel, en enrober le poulet et laisser mariner au moins 2 heures.",
        "Préchauffer le four à 210 °C et rôtir les pommes de terre en quartiers avec le reste d'huile, 35 minutes.",
        "Enfiler le poulet sur des brochettes.",
        "Les griller sous le gril du four, 12 minutes, en les retournant, jusqu'à ce qu'elles soient dorées et cuites à cœur.",
        "Servir avec les pommes de terre et la salade de tomates et d'oignon rouge émincé."],
       rest=120,
       storage="Se gardent 2 jours au réfrigérateur.")

recipe("sardinas-plancha-salade-poivrons-grilles", "Sardinas a la plancha, salade de poivrons grillés et pommes de terre",
       "Les sardines des chiringuitos de la côte andalouse : saisies entières à la plancha avec du gros sel, servies avec une salade de poivrons rouges grillés et pelés à l'huile d'olive et à l'ail, et des pommes de terre.",
       4, 25, 40, ["plat", "poele", "monde", "economique"],
       ["sardine 800 g | vidées", "poivron 4 piece | rouges", "oignon-rouge 1 piece", "ail 1 piece", "huile-olive 4 tbsp",
        "vinaigre 2 tbsp", "pomme-de-terre 800 g", "persil 10 g", "citron 1 piece | en quartiers"],
       ["Rôtir les poivrons entiers 35 minutes au four à 220 °C, jusqu'à ce que la peau noircisse, puis les laisser tiédir couverts.",
        "Cuire les pommes de terre 20 minutes à l'eau salée.",
        "Peler et effiler les poivrons, et les assaisonner avec l'oignon rouge émincé, l'ail haché, le vinaigre et la moitié de l'huile.",
        "Saler les sardines et les saisir dans une poêle très chaude huilée, 3 minutes de chaque côté, jusqu'à ce que la peau soit grillée.",
        "Servir avec la salade de poivrons, les pommes de terre persillées et le citron."],
       storage="La salade de poivrons se garde 4 jours ; les sardines, au moment.")

recipe("ensaladilla-rusa-thon-oeufs", "Ensaladilla rusa, salade de pommes de terre au thon et aux œufs",
       "La salade de tous les bars à tapas d'Espagne : des pommes de terre, des carottes et des petits pois en petits dés, liés à la mayonnaise avec du thon, des œufs durs et des olives, servis bien frais.",
       4, 25, 25, ["plat", "salade", "monde", "lunch-box"],
       ["pomme-de-terre 800 g", "carotte 2 piece", "petit-pois 150 g", "oeuf 4 piece", "thon-boite 250 g | égoutté", "olive 60 g",
        "mayonnaise 150 g", "jus-citron 1 tbsp"],
       ["Cuire les pommes de terre et les carottes entières 20 minutes à l'eau salée, en ajoutant les petits pois les 5 dernières minutes.",
        "Cuire les œufs 10 minutes, les refroidir et les écaler.",
        "Éplucher et couper les pommes de terre et les carottes en petits dés, et laisser refroidir.",
        "Mélanger les légumes avec le thon émietté, trois œufs hachés, la mayonnaise et le jus de citron, et saler.",
        "Décorer du dernier œuf et des olives, et réfrigérer au moins 1 heure avant de servir."],
       rest=60,
       storage="Se garde 2 jours au réfrigérateur.")

# --- Catalogne, Valence et Baléares -----------------------------------------------------------

recipe("arroz-lapin-haricots-verts-poivron", "Arroz de conejo, riz au lapin, haricots verts et poivron",
       "Le riz du dimanche dans l'arrière-pays valencien, cousin de la paella des campagnes : du lapin doré longuement, des haricots verts, du poivron et de la tomate, et du riz rond cuit sans remuer dans le bouillon au paprika jusqu'à former une fine croûte au fond.",
       4, 20, 55, ["plat", "monde"],
       ["lapin 700 g | en morceaux", "riz-rond 320 g", "haricot-vert 250 g", "poivron 1 piece", "tomate 2 piece", "ail 3 piece",
        "paprika 4 g", "curcuma 1 g", "thym 1 g", "bouillon-volaille 1 piece", "eau 1100 ml", "huile-olive 4 tbsp"],
       ["Dorer le lapin salé dans l'huile, dans une grande poêle, 15 minutes, jusqu'à ce qu'il soit bien coloré.",
        "Ajouter les haricots verts en tronçons et le poivron en lanières, 5 minutes, puis l'ail, les tomates râpées et le paprika, 3 minutes.",
        "Verser l'eau, le bouillon émietté, le curcuma et le thym, et cuire 15 minutes.",
        "Répartir le riz en pluie, cuire 18 minutes sans remuer, puis monter le feu 1 minute pour former la croûte.",
        "Laisser reposer 5 minutes sous un torchon et servir."],
       storage="Se garde 2 jours au réfrigérateur.")

recipe("arroz-caldoso-crevettes-encornets", "Arroz caldoso, riz en bouillon aux crevettes et aux encornets",
       "Le riz « bouillon » de la côte méditerranéenne, à mi-chemin entre la soupe et la paella : du riz rond cuit dans un bouillon parfumé au paprika et à la tomate avec des encornets et des crevettes, servi encore juteux dans des assiettes creuses.",
       4, 20, 35, ["plat", "soupe", "monde"],
       ["crevette 400 g | décortiquées", "encornet 400 g | en anneaux", "riz-rond 280 g", "oignon 1 piece", "poivron 1 piece",
        "ail 3 piece", "tomate 2 piece", "paprika 4 g", "curcuma 1 g", "bouillon-legumes 1 piece", "eau 1400 ml",
        "huile-olive 4 tbsp", "persil 15 g", "jus-citron 2 tbsp"],
       ["Faire revenir les encornets dans l'huile, 5 minutes, puis l'oignon, le poivron et l'ail hachés, 8 minutes.",
        "Ajouter les tomates râpées et le paprika, et cuire 5 minutes.",
        "Ajouter le riz, le remuer 1 minute, puis verser l'eau chaude, le bouillon émietté et le curcuma.",
        "Cuire 16 minutes à petits bouillons, ajouter les crevettes et cuire 3 minutes, jusqu'à ce qu'elles soient roses ; le riz doit rester dans un bouillon abondant.",
        "Hors du feu, ajouter le persil et le jus de citron, et servir aussitôt."],
       storage="Meilleur tout juste fait ; le riz continue de boire le bouillon.")

recipe("zarzuela-poissons-crevettes-encornets", "Zarzuela, ragoût catalan de poisson, crevettes et encornets",
       "Le ragoût de poissons de Barcelone, nommé d'après l'opérette pour sa variété : du poisson blanc, des encornets et des crevettes cuits dans une sauce à la tomate, à l'oignon et au vin blanc, liée à la picada d'amandes, d'ail et de pain frit. Servi avec du pain pour saucer.",
       4, 25, 40, ["plat", "mijote", "monde"],
       ["cabillaud 500 g | en gros morceaux", "crevette 250 g | décortiquées", "encornet 300 g | en anneaux", "oignon 2 piece",
        "tomate 3 piece", "ail 3 piece", "vin-blanc 150 ml", "paprika 3 g", "laurier 1 piece", "amande 30 g", "pain 230 g | dont 30 g pour la picada",
        "persil 15 g", "eau 400 ml", "huile-olive 4 tbsp"],
       ["Faire dorer les amandes, l'ail et une tranche de pain dans l'huile, 3 minutes, et les piler avec le persil en une pâte : la picada.",
        "Dans la même huile, faire revenir les encornets 5 minutes, puis les oignons hachés, 10 minutes, jusqu'à ce qu'ils soient dorés.",
        "Ajouter les tomates râpées, le paprika et le laurier, cuire 8 minutes, puis verser le vin et l'eau, et mijoter 10 minutes.",
        "Ajouter le poisson et la picada, cuire 6 minutes à frémissement, puis les crevettes, 3 minutes, jusqu'à ce qu'elles soient roses.",
        "Servir dans des assiettes creuses avec le reste du pain."],
       storage="Se garde 1 jour au réfrigérateur.")

recipe("conejo-ajillo-lapin-pommes-de-terre", "Conejo al ajillo, lapin à l'ail et au vin blanc, pommes de terre",
       "Le lapin des tavernes de Castille et de Catalogne : des morceaux de lapin dorés lentement à l'huile d'olive avec une tête d'ail entière, puis déglacés au vin blanc avec du thym et du laurier. Servi avec des pommes de terre sautées.",
       4, 20, 50, ["plat", "poele", "monde"],
       ["lapin 800 g | en petits morceaux", "ail 10 piece | en chemise", "vin-blanc 150 ml", "thym 1 g", "laurier 2 piece", "piment 1 g",
        "huile-olive 4 tbsp", "pomme-de-terre 800 g", "persil 15 g"],
       ["Saler le lapin et le dorer dans la moitié de l'huile avec l'ail, 20 minutes à feu moyen, en le retournant, jusqu'à ce qu'il soit bien coloré.",
        "Verser le vin, ajouter le thym, le laurier et le piment, couvrir et cuire 20 minutes, jusqu'à ce que la viande soit tendre.",
        "Pendant ce temps, sauter les pommes de terre en cubes dans le reste d'huile, 25 minutes, jusqu'à ce qu'elles soient dorées.",
        "Découvrir le lapin et laisser réduire 5 minutes, jusqu'à ce que la sauce nappe.",
        "Parsemer de persil et servir avec les pommes de terre."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("fricando-veau-champignons-pommes-de-terre", "Fricandó, veau aux champignons à la catalane",
       "Le ragoût des grands-mères de Catalogne : de fines tranches de veau farinées et dorées, mijotées avec une sauce à l'oignon, à la tomate et au vin blanc, des champignons, et liées à la picada, un pilé d'amandes, d'ail et de persil. Les champignons de Paris remplacent les mousserons.",
       4, 25, 60, ["plat", "mijote", "monde"],
       ["veau-escalope 700 g | en fines tranches", "farine 30 g", "champignon 300 g", "oignon 2 piece", "tomate 2 piece", "ail 2 piece",
        "vin-blanc 150 ml", "laurier 1 piece", "thym 1 g", "amande 30 g", "persil 10 g", "bouillon-boeuf 1 piece", "eau 400 ml",
        "huile-olive 4 tbsp", "pomme-de-terre 800 g"],
       ["Fariner le veau et le dorer dans l'huile, 2 minutes de chaque côté, puis le retirer.",
        "Faire fondre les oignons hachés, 12 minutes, jusqu'à ce qu'ils soient dorés, puis les tomates râpées, 5 minutes.",
        "Remettre le veau, verser le vin, l'eau, le bouillon, le laurier et le thym, et mijoter 30 minutes ; cuire les pommes de terre 20 minutes à l'eau salée.",
        "Piler les amandes grillées avec l'ail et le persil, et les ajouter avec les champignons émincés ; cuire 10 minutes, jusqu'à ce que la sauce épaississe.",
        "Servir avec les pommes de terre."],
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("berenjenas-rellenas-mallorquinas-boeuf", "Berenjenas rellenas, aubergines farcies à la majorquine",
       "Les aubergines farcies des Baléares : la chair des aubergines mêlée à du bœuf haché, à l'oignon et à la tomate, regarnie dans les demi-aubergines, nappée de béchamel et gratinée. Avec du riz.",
       4, 30, 50, ["plat", "four", "monde"],
       ["aubergine 4 piece", "boeuf-hache 400 g", "oignon 1 piece", "ail 2 piece", "tomate-concassee 250 g", "farine 25 g", "beurre 25 g",
        "lait 300 ml", "emmental 60 g | râpé", "muscade 1 g", "huile-olive 3 tbsp", "riz 240 g"],
       ["Couper les aubergines en deux, quadriller la chair, huiler et cuire 20 minutes au four à 200 °C, puis évider en gardant la chair.",
        "Faire revenir l'oignon et l'ail hachés dans l'huile, 5 minutes, puis le bœuf, 6 minutes, la chair hachée et la tomate, 10 minutes.",
        "Préparer la béchamel avec le beurre, la farine et le lait, 5 minutes, et la parfumer de muscade.",
        "Garnir les aubergines de farce, napper de béchamel, parsemer de fromage et gratiner 20 minutes, jusqu'à ce que le dessus soit doré ; cuire le riz.",
        "Servir avec le riz."],
       storage="Se gardent 3 jours au réfrigérateur ; réchauffer au four.")

recipe("pollo-patatas-a-lo-pobre", "Poulet rôti et patatas a lo pobre, pommes de terre fondantes aux poivrons",
       "Les « pommes de terre du pauvre » d'Andalousie, cuites lentement à l'huile d'olive avec des oignons et des poivrons jusqu'à être fondantes, et relevées d'un trait de vinaigre, servies avec des cuisses de poulet rôties à l'ail, au paprika et au vin blanc.",
       4, 20, 50, ["plat", "four", "monde"],
       ["poulet-cuisse 4 piece", "ail 4 piece", "thym 1 g", "paprika 3 g", "vin-blanc 100 ml", "jus-citron 2 tbsp", "huile-olive 4 tbsp",
        "pomme-de-terre 800 g", "poivron 2 piece | 1 vert, 1 rouge", "oignon 2 piece", "vinaigre 1 tbsp"],
       ["Préchauffer le four à 200 °C ; frotter le poulet d'ail pilé, de paprika, de thym, de jus de citron, d'un peu d'huile et de sel.",
        "Rôtir le poulet 45 minutes, en l'arrosant du vin à mi-cuisson, jusqu'à ce que la peau soit dorée.",
        "Pendant ce temps, cuire les pommes de terre en fines rondelles, les oignons et les poivrons émincés dans le reste d'huile, 35 minutes à feu doux et à couvert, en remuant de temps en temps.",
        "Découvrir les pommes de terre, monter le feu 5 minutes pour les dorer légèrement et ajouter le vinaigre.",
        "Servir le poulet avec son jus et les pommes de terre."],
       storage="Se garde 3 jours au réfrigérateur.")

# --- Petit-déjeuner et desserts ---------------------------------------------------------------

recipe("magdalenas-citron", "Magdalenas, petits gâteaux espagnols au citron",
       "Les petits gâteaux du petit-déjeuner espagnol, trempés dans le café au lait : une pâte à l'huile, aux œufs et au zeste de citron, cuite dans des caissettes en papier jusqu'à former un joli dôme sucré et croustillant.",
       6, 15, 20, ["petit-dejeuner", "four", "monde"],
       ["farine 250 g", "sucre 200 g | dont 20 g pour le dessus", "oeuf 3 piece", "huile-tournesol 150 ml", "lait 100 ml",
        "levure-chimique 10 g", "citron 1 piece | le zeste", "sel 1 g"],
       ["Fouetter les œufs et le sucre 5 minutes, jusqu'à ce que le mélange blanchisse et double de volume.",
        "Ajouter l'huile en filet, le lait et le zeste de citron, puis la farine, la levure et le sel tamisés.",
        "Couvrir et laisser reposer la pâte 1 heure au réfrigérateur, pour former le dôme à la cuisson.",
        "Préchauffer le four à 220 °C, remplir douze caissettes aux trois quarts et saupoudrer de sucre.",
        "Enfourner, baisser à 190 °C et cuire 18 à 20 minutes, jusqu'à ce que les gâteaux soient gonflés et dorés."],
       rest=60,
       storage="Se gardent 4 jours dans une boîte hermétique.")

recipe("tarta-santiago-amandes-citron", "Tarta de Santiago, gâteau galicien aux amandes",
       "Le gâteau des pèlerins de Saint-Jacques-de-Compostelle : des amandes en poudre, du sucre, des œufs et du zeste de citron, sans farine ni beurre dans la pâte, cuit jusqu'à être doré et moelleux, et saupoudré de sucre glace autour d'un pochoir en forme de croix.",
       8, 15, 40, ["dessert", "four", "monde"],
       ["poudre-amande 250 g", "sucre 220 g", "oeuf 5 piece", "citron 1 piece | le zeste", "cannelle 1 g", "sucre-glace 20 g",
        "beurre 10 g | pour le moule"],
       ["Préchauffer le four à 180 °C et beurrer un moule rond.",
        "Fouetter les œufs et le sucre 4 minutes, jusqu'à ce que le mélange mousse.",
        "Incorporer les amandes, le zeste de citron et la cannelle à la spatule.",
        "Verser dans le moule et cuire 35 à 40 minutes, jusqu'à ce que le dessus soit doré et qu'une lame ressorte sèche.",
        "Laisser refroidir, poser un pochoir au centre et saupoudrer de sucre glace."],
       storage="Se garde 4 jours sous une cloche.")

recipe("churros-chocolat-chaud", "Churros et chocolat chaud épais",
       "Le goûter et le petit-déjeuner des dimanches en Espagne : des bâtonnets de pâte à l'eau poussés à la douille cannelée, frits jusqu'à être croustillants et roulés dans le sucre à la cannelle, à tremper dans un chocolat chaud si épais qu'il nappe la cuillère.",
       4, 20, 25, ["dessert", "poele", "monde"],
       ["farine 200 g", "eau 250 ml", "sel 2 g", "huile-tournesol 100 ml | pour la friture", "sucre 70 g | dont 25 g pour le chocolat",
        "cannelle 1 g", "chocolat-noir 120 g", "lait 500 ml", "fecule-mais 15 g"],
       ["Porter l'eau salée à ébullition, verser la farine d'un coup et mélanger 1 minute, jusqu'à une pâte lisse qui se détache, puis laisser tiédir.",
        "Délayer la fécule dans un peu de lait froid, chauffer le reste du lait avec le chocolat et une partie du sucre, puis ajouter la fécule et cuire 5 minutes en fouettant, jusqu'à ce qu'il épaississe.",
        "Pousser la pâte à la douille cannelée en bâtonnets directement dans l'huile chaude.",
        "Frire 3 minutes en retournant, jusqu'à ce qu'ils soient dorés, puis égoutter sur du papier absorbant.",
        "Rouler les churros dans le reste du sucre mélangé à la cannelle et servir avec le chocolat chaud."],
       storage="Meilleurs tout juste faits ; le chocolat se garde 2 jours au réfrigérateur.")

recipe("crema-catalana-cannelle-citron", "Crema catalana, crème à la cannelle et au citron, sucre brûlé",
       "La crème de la Saint-Joseph en Catalogne : une crème aux jaunes d'œufs cuite sur le feu, parfumée de zeste de citron et de cannelle, versée dans des plats plats et recouverte au dernier moment d'une fine croûte de sucre caramélisé.",
       6, 15, 15, ["dessert", "monde"],
       ["lait 750 ml", "oeuf 6 piece | les jaunes", "sucre 150 g | dont 50 g pour caraméliser", "fecule-mais 30 g", "cannelle 2 g | ou un bâton",
        "citron 1 piece | le zeste"],
       ["Faire infuser le lait avec le zeste de citron et la cannelle, 10 minutes à feu doux, puis filtrer.",
        "Fouetter les jaunes avec la plus grande partie du sucre et la fécule, puis verser le lait chaud en fouettant.",
        "Remettre sur feu doux et cuire 5 minutes en remuant sans cesse, jusqu'à ce que la crème nappe et épaississe, sans bouillir.",
        "Verser dans des plats à crème et réfrigérer au moins 4 heures.",
        "Au moment de servir, saupoudrer du reste du sucre et le caraméliser au chalumeau ou sous le gril."],
       rest=240,
       storage="Se garde 2 jours au réfrigérateur, sans le sucre brûlé.")

recipe("leche-frita-cannelle", "Leche frita, lait frit à la cannelle",
       "Le dessert des grands-mères du nord de l'Espagne : une crème au lait parfumée au citron et à la cannelle, cuite très épaisse puis refroidie, découpée en carrés, panée et frite, et roulée dans le sucre à la cannelle. Croustillante dehors, fondante dedans.",
       6, 25, 25, ["dessert", "poele", "monde"],
       ["lait 750 ml", "fecule-mais 60 g", "farine 100 g | dont 40 g pour paner", "sucre 150 g | dont 30 g pour enrober",
        "oeuf 3 piece | 1 jaune dans la crème, le reste pour paner", "citron 1 piece | le zeste", "cannelle 3 g", "beurre 20 g",
        "huile-tournesol 100 ml"],
       ["Faire infuser le lait avec le zeste et une partie de la cannelle, 10 minutes, puis filtrer.",
        "Fouetter le jaune, la plus grande partie du sucre, la fécule et une partie de la farine avec un peu de lait froid, puis ajouter le lait chaud et le beurre, et cuire 8 minutes en remuant, jusqu'à une crème très épaisse.",
        "Verser sur 2 cm d'épaisseur dans un plat beurré, filmer au contact et réfrigérer au moins 4 heures, jusqu'à ce qu'elle soit ferme.",
        "Couper en carrés, les passer dans le reste de farine puis dans les œufs battus, et les frire 2 minutes de chaque côté, jusqu'à ce qu'ils soient dorés.",
        "Égoutter et rouler dans le reste du sucre mélangé à la cannelle."],
       rest=240,
       storage="La crème se garde 3 jours au réfrigérateur ; frire au moment.")

recipe("quesada-pasiega-fromage-blanc-citron", "Quesada pasiega, gâteau au fromage frais de Cantabrie",
       "Le gâteau des vallées pasiegas de Cantabrie, entre le flan et le gâteau au fromage : du fromage frais, des œufs, du sucre, un peu de farine et de beurre, parfumés au citron et à la cannelle, cuit jusqu'à être caramélisé dessus. Le fromage blanc remplace le requesón.",
       8, 15, 50, ["dessert", "four", "monde"],
       ["fromage-blanc 500 g", "sucre 150 g", "oeuf 4 piece", "farine 60 g", "beurre 60 g | fondu", "citron 1 piece | le zeste",
        "cannelle 1 g"],
       ["Préchauffer le four à 180 °C et beurrer un moule.",
        "Fouetter les œufs et le sucre, puis ajouter le fromage blanc, le beurre fondu et le zeste de citron.",
        "Incorporer la farine et la cannelle, jusqu'à une pâte lisse et fluide.",
        "Verser dans le moule et cuire 45 à 50 minutes, jusqu'à ce que le dessus soit bien doré et que le centre soit juste pris.",
        "Laisser refroidir complètement, puis réfrigérer avant de servir."],
       storage="Se garde 3 jours au réfrigérateur.")
