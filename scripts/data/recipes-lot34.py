# Trente-quatrième lot de recettes originales — exécuté par scripts/generate-recipes-lot34.py.
# Suite de la boulangerie et des bases (tag « boulangerie »), après le lot 33 : pains de campagne,
# fougasse, chapatis, scones, pâte à choux, et les bases sucrées et salées qui manquaient
# (crème anglaise, caramel, ganache, chantilly, sauces, bouillon de poulet, houmous).
# Les bases sucrées ne portent pas le tag « dessert » : ce ne sont pas des desserts à proposer
# seuls au menu ; la crème y est donc la crème commune (« creme »).
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

recipe("pain-campagne-seigle", "Pain de campagne au seigle",
       "Un pain de campagne à la mie dense et au goût légèrement acidulé, avec un cinquième de farine de seigle. Peu de levure et une longue pousse, pour une belle croûte.",
       8, 20, 40, ["boulangerie", "four", "economique"],
       ["farine 400 g", "farine-seigle 100 g", "eau 340 ml | tiède", "levure-boulangere 5 g", "sel 10 g"],
       ["Mélanger les farines et la levure, verser l'eau et laisser reposer 20 minutes.",
        "Ajouter le sel et pétrir 8 minutes, jusqu'à une pâte souple et un peu collante.",
        "Couvrir et laisser lever 2 heures, en rabattant la pâte sur elle-même au bout d'une heure.",
        "Façonner en boule serrée, poser sur un torchon fariné et laisser lever encore 1 heure.",
        "Préchauffer le four à 240 °C avec un bol d'eau dans le bas, entailler la boule en croix et cuire 40 minutes, jusqu'à une croûte brune qui sonne creux.",
        "Laisser refroidir sur une grille au moins 1 heure avant de couper."],
       rest=200,
       storage="Se garde 4 à 5 jours dans un torchon, ou 2 mois au congélateur en tranches.")

recipe("fougasse-olives-herbes", "Fougasse aux olives et aux herbes",
       "Une fougasse provençale à l'huile d'olive, garnie d'olives et d'herbes, découpée en feuille avant la cuisson. À partager à l'apéritif ou avec une salade.",
       6, 25, 20, ["boulangerie", "four"],
       ["farine 400 g", "eau 250 ml | tiède", "levure-boulangere 5 g", "huile-olive 4 tbsp", "olive 100 g | dénoyautées, en rondelles",
        "herbes-provence 2 g", "sel 8 g"],
       ["Mélanger la farine, la levure, le sel, la moitié de l'huile et l'eau, puis pétrir 8 minutes, jusqu'à une pâte souple.",
        "Incorporer les olives et les herbes, couvrir et laisser lever 1 heure 30.",
        "Étaler la pâte en ovale sur une plaque, inciser des fentes en forme de feuille et les écarter avec les doigts.",
        "Laisser lever 20 minutes, préchauffer le four à 230 °C et badigeonner avec le reste d'huile.",
        "Cuire 18 à 20 minutes, jusqu'à ce que la fougasse soit bien dorée."],
       rest=110,
       storage="Meilleure le jour même ; se garde 2 jours dans un torchon, réchauffée 5 minutes au four.")

recipe("pain-graines-avoine", "Pain aux graines et aux flocons d'avoine",
       "Un pain moelleux plein de graines de sésame, de chia et de flocons d'avoine, cuit en moule. Facile à trancher pour les tartines.",
       8, 20, 40, ["boulangerie", "four"],
       ["farine 400 g", "flocon-avoine 50 g", "graine-sesame 30 g", "graine-chia 15 g", "eau 330 ml | tiède",
        "levure-boulangere 7 g", "miel 10 g", "sel 9 g"],
       ["Délayer la levure et le miel dans l'eau tiède.",
        "Mélanger la farine, les flocons, les graines et le sel, verser l'eau et pétrir 8 minutes, jusqu'à une pâte souple.",
        "Couvrir et laisser lever 1 heure 15, jusqu'à ce que la pâte double.",
        "Façonner en boudin, poser dans un moule à cake huilé et laisser lever 45 minutes.",
        "Préchauffer le four à 210 °C et cuire 35 à 40 minutes, jusqu'à ce que le dessus soit doré et que le pain sonne creux une fois démoulé.",
        "Laisser refroidir sur une grille avant de trancher."],
       rest=120,
       storage="Se garde 4 jours dans un sac, ou 2 mois au congélateur en tranches.")

recipe("chapatis-farine-complete", "Chapatis à la farine complète",
       "Les galettes de pain indiennes, sans levure : de la farine complète, de l'eau et un filet d'huile, cuites quelques minutes à la poêle. Pour accompagner un curry ou un dal.",
       8, 20, 15, ["boulangerie", "poele", "monde", "economique"],
       ["farine-complete 250 g", "eau 160 ml | tiède", "huile-tournesol 1 tbsp", "sel 3 g"],
       ["Mélanger la farine et le sel, ajouter l'huile et l'eau, puis pétrir 5 minutes, jusqu'à une pâte souple.",
        "Couvrir et laisser reposer 20 minutes.",
        "Diviser en huit boules et étaler chacune en disque fin au rouleau.",
        "Cuire dans une poêle sèche bien chaude, 1 minute de chaque côté, en appuyant avec un torchon pour que la galette gonfle.",
        "Garder les chapatis empilés dans un torchon propre jusqu'au repas."],
       rest=20,
       storage="Se gardent 2 jours dans un torchon, ou 1 mois au congélateur.")

recipe("scones-maison", "Scones maison",
       "Les petits pains britanniques du thé, à la levure chimique : une pâte rapide au beurre et au lait, à fendre et à garnir de confiture. Prêts en une demi-heure.",
       8, 15, 14, ["boulangerie", "four", "petit-dejeuner", "monde"],
       ["farine 250 g", "levure-chimique 10 g", "beurre 60 g | froid", "sucre 30 g", "lait 130 ml", "oeuf 1 piece | battu",
        "sel 2 g"],
       ["Préchauffer le four à 220 °C.",
        "Sabler la farine, la levure, le sucre, le sel et le beurre en dés du bout des doigts.",
        "Ajouter le lait et presque tout l'œuf battu, et rassembler la pâte sans la pétrir.",
        "Aplatir sur 2,5 cm, découper des disques et les poser sur une plaque ; dorer avec le reste d'œuf.",
        "Cuire 12 à 14 minutes, jusqu'à ce qu'ils soient gonflés et dorés."],
       storage="Meilleurs tièdes ; se gardent 2 jours dans une boîte, ou 1 mois au congélateur.")

recipe("pate-a-choux", "Pâte à choux",
       "La pâte des choux, éclairs et chouquettes : eau, lait et beurre portés à ébullition, la farine desséchée sur le feu, puis les œufs ajoutés un à un. Une fournée d'une trentaine de choux.",
       6, 20, 25, ["boulangerie", "four"],
       ["eau 125 ml", "lait 125 ml", "beurre 100 g", "farine 150 g", "oeuf 4 piece", "sel 2 g"],
       ["Préchauffer le four à 180 °C.",
        "Porter l'eau, le lait, le beurre et le sel à ébullition dans une casserole.",
        "Hors du feu, verser la farine d'un coup et mélanger vivement, puis remettre 1 à 2 minutes sur feu doux, jusqu'à ce que la pâte se détache des parois.",
        "Hors du feu, ajouter les œufs un à un en mélangeant bien entre chaque, jusqu'à une pâte lisse qui forme un ruban en tombant.",
        "Dresser en petits tas sur une plaque et cuire 25 minutes sans ouvrir le four, jusqu'à ce que les choux soient gonflés et bien dorés."],
       storage="Les choux cuits se gardent 2 jours dans une boîte, ou 2 mois au congélateur ; 5 minutes au four pour les raffermir.")

recipe("gougeres-comte", "Gougères au comté",
       "Des petits choux salés au comté, croustillants dehors et moelleux dedans, à servir tièdes à l'apéritif. La pâte à choux, relevée de muscade et de poivre.",
       8, 20, 25, ["boulangerie", "four"],
       ["eau 125 ml", "lait 125 ml", "beurre 90 g", "farine 150 g", "oeuf 4 piece", "comte 100 g | râpé", "sel 2 g",
        "muscade ?", "poivre ?"],
       ["Préchauffer le four à 190 °C.",
        "Porter l'eau, le lait, le beurre et le sel à ébullition.",
        "Hors du feu, verser la farine d'un coup et mélanger vivement, puis dessécher 1 à 2 minutes sur feu doux, jusqu'à ce que la pâte se détache des parois.",
        "Hors du feu, ajouter les œufs un à un, puis les trois quarts du comté, la muscade et le poivre.",
        "Dresser en petits tas sur une plaque, parsemer du reste de comté et cuire 25 minutes sans ouvrir le four, jusqu'à ce qu'elles soient gonflées et dorées."],
       storage="Se gardent 2 jours dans une boîte, ou 2 mois au congélateur crues ou cuites ; 5 minutes au four avant de servir.")

recipe("croutons-ail-pain-rassis", "Croûtons à l'ail",
       "Le pain rassis coupé en dés, doré à la poêle avec de l'huile d'olive, de l'ail et des herbes. Pour les soupes et les salades.",
       6, 5, 10, ["boulangerie", "poele", "anti-gaspi", "economique", "express"],
       ["pain 200 g | rassis", "huile-olive 3 tbsp", "ail 1 piece", "herbes-provence 1 g", "sel ?"],
       ["Couper le pain en dés de 1,5 cm.",
        "Chauffer l'huile avec l'ail écrasé dans une grande poêle à feu moyen.",
        "Ajouter le pain et les herbes, et dorer 8 à 10 minutes en remuant souvent, jusqu'à ce que les dés soient croustillants partout.",
        "Retirer l'ail, saler et laisser refroidir sur du papier absorbant."],
       storage="Se gardent 5 jours dans une boîte fermée.")

recipe("creme-anglaise-vanille", "Crème anglaise à la vanille",
       "Une crème fluide au lait, aux jaunes d'œufs et à la vanille, cuite doucement jusqu'à ce qu'elle nappe la cuillère. Pour les gâteaux au chocolat, les îles flottantes ou les fruits.",
       6, 10, 12, ["boulangerie", "economique"],
       ["lait 500 ml", "oeuf 5 piece | les jaunes", "sucre 80 g", "extrait-vanille 2 tsp"],
       ["Chauffer le lait avec la vanille jusqu'à frémissement.",
        "Fouetter les jaunes avec le sucre jusqu'à ce qu'ils blanchissent.",
        "Verser le lait chaud sur les jaunes en fouettant, puis remettre dans la casserole.",
        "Cuire à feu doux 8 à 10 minutes en remuant sans arrêt à la spatule, sans faire bouillir, jusqu'à ce que la crème nappe la spatule.",
        "Verser aussitôt dans un bol froid, laisser refroidir puis réfrigérer."],
       storage="Se garde 2 jours au réfrigérateur, couverte.")

recipe("coulis-fruits-rouges", "Coulis de fruits rouges",
       "Des framboises fraîches ou surgelées cuites cinq minutes avec un peu de sucre et de citron, puis filtrées. Pour napper un yaourt, une panna cotta ou un gâteau.",
       6, 5, 5, ["boulangerie", "express", "economique"],
       ["framboise 300 g | fraîches ou surgelées", "sucre 50 g", "jus-citron 1 tbsp"],
       ["Mettre les framboises, le sucre et le jus de citron dans une casserole.",
        "Cuire 5 minutes à feu moyen en écrasant les fruits, jusqu'à ce qu'ils soient fondus.",
        "Mixer puis filtrer au tamis pour retirer les pépins ; laisser refroidir."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur.")

recipe("caramel-beurre-sale", "Caramel au beurre salé",
       "Un caramel à sec, décuit à la crème chaude et lié au beurre demi-sel. Une sauce coulante pour les crêpes, les glaces et les pommes.",
       8, 5, 12, ["boulangerie", "economique"],
       ["sucre 150 g", "creme 150 ml | entière, chaude", "beurre 40 g | demi-sel", "sel 1 g"],
       ["Faire fondre le sucre à sec dans une casserole à feu moyen, sans remuer, jusqu'à un caramel ambré.",
        "Hors du feu, verser la crème chaude petit à petit en fouettant : attention aux projections.",
        "Remettre 2 minutes sur feu doux en fouettant, jusqu'à ce que le caramel soit lisse.",
        "Hors du feu, ajouter le beurre et le sel, et fouetter jusqu'à ce qu'il soit fondu ; laisser tiédir."],
       storage="Se garde 2 semaines au réfrigérateur en pot ; se détend quelques secondes au bain-marie.")

recipe("ganache-chocolat", "Ganache au chocolat",
       "Du chocolat noir fondu dans la crème chaude : une ganache lisse pour napper un gâteau, fourrer des choux ou faire des truffes une fois prise.",
       8, 10, 3, ["boulangerie", "express"],
       ["chocolat-noir 200 g", "creme 200 ml | entière", "beurre 20 g"],
       ["Hacher le chocolat et le mettre dans un bol.",
        "Porter la crème à frémissement et la verser sur le chocolat.",
        "Attendre 1 minute, puis mélanger du centre vers les bords jusqu'à ce que la ganache soit lisse et brillante.",
        "Ajouter le beurre et mélanger ; utiliser tiède pour napper, ou laisser prendre 1 heure au frais pour fourrer."],
       rest=60,
       storage="Se garde 1 semaine au réfrigérateur, film au contact.")

recipe("chantilly-maison", "Chantilly maison",
       "De la crème entière bien froide fouettée avec un peu de sucre glace et de vanille, jusqu'à ce qu'elle tienne au fouet. Pour les fruits, les gâteaux et le chocolat chaud.",
       6, 8, 0, ["boulangerie", "sans-cuisson", "express"],
       ["creme 250 ml | entière, très froide", "sucre-glace 25 g", "extrait-vanille 1 tsp ?"],
       ["Mettre le bol et le fouet 10 minutes au congélateur.",
        "Fouetter la crème à vitesse moyenne 2 minutes, jusqu'à ce qu'elle mousse.",
        "Ajouter le sucre glace et la vanille, puis fouetter à vitesse rapide 2 à 3 minutes, jusqu'à ce que la crème tienne au fouet ; s'arrêter aussitôt."],
       storage="Se garde 24 heures au réfrigérateur ; refouetter quelques secondes avant de servir.")

recipe("sauce-barbecue-maison", "Sauce barbecue maison",
       "Une sauce barbecue sucrée-fumée au ketchup, au miel et au paprika, mijotée dix minutes. Pour les travers, les burgers, le poulet ou les légumes grillés.",
       8, 5, 10, ["boulangerie", "express", "economique", "monde"],
       ["ketchup 150 g", "miel 40 g", "vinaigre 30 ml", "sauce-soja 2 tbsp", "moutarde 10 g", "paprika 2 g | fumé si possible",
        "ail 1 piece"],
       ["Mettre tous les ingrédients dans une petite casserole, avec l'ail râpé.",
        "Porter à frémissement et cuire 10 minutes à feu doux en remuant, jusqu'à ce que la sauce épaississe.",
        "Laisser refroidir et mettre en pot."],
       storage="Se garde 2 semaines au réfrigérateur en pot fermé.")

recipe("chimichurri-persil", "Chimichurri au persil",
       "La sauce verte argentine : persil haché, ail, vinaigre, huile d'olive et une pointe de piment. Pour les viandes grillées, les légumes rôtis et les pommes de terre.",
       6, 10, 0, ["boulangerie", "sans-cuisson", "express", "monde"],
       ["persil 40 g", "ail 2 piece", "vinaigre 30 ml | de vin rouge", "huile-olive 100 ml", "herbes-provence 1 g | ou origan",
        "piment ?", "sel ?"],
       ["Hacher finement le persil et l'ail.",
        "Mélanger avec le vinaigre, les herbes, le piment et le sel.",
        "Ajouter l'huile, mélanger et laisser reposer 10 minutes avant de servir pour que les saveurs se mêlent."],
       storage="Se garde 4 jours au réfrigérateur, couvert d'huile.")

recipe("sauce-yaourt-ail-herbes", "Sauce yaourt à l'ail et aux herbes",
       "Une sauce blanche fraîche au yaourt, à l'ail, à la ciboulette et à la menthe. Pour les wraps, les falafels, les légumes rôtis et les grillades.",
       4, 5, 0, ["boulangerie", "sans-cuisson", "express", "economique"],
       ["yaourt 2 piece | nature", "ail 1 piece", "ciboulette 10 g", "menthe 5 g ?", "jus-citron 1 tbsp", "huile-olive 1 tbsp",
        "sel ?", "poivre ?"],
       ["Râper l'ail et ciseler la ciboulette et la menthe.",
        "Mélanger le yaourt, l'ail, les herbes, le jus de citron et l'huile, puis saler et poivrer.",
        "Laisser reposer 10 minutes au frais avant de servir."],
       storage="Se garde 3 jours au réfrigérateur.")

recipe("oignons-confits-balsamique", "Oignons confits au balsamique",
       "Des oignons émincés fondus longuement au beurre, puis caramélisés au sucre roux et au vinaigre balsamique. Pour les burgers, les tartes, les quiches et les fromages.",
       6, 10, 40, ["boulangerie", "mijote", "batch-cooking", "economique"],
       ["oignon 4 piece", "beurre 20 g", "sucre-roux 30 g", "vinaigre-balsamique 30 ml", "thym 1 g", "sel ?"],
       ["Émincer finement les oignons.",
        "Les faire fondre dans le beurre avec le thym et une pincée de sel, 25 minutes à feu doux à couvert, en remuant de temps en temps.",
        "Découvrir, ajouter le sucre roux et le vinaigre, et cuire encore 15 minutes en remuant, jusqu'à ce que les oignons soient bruns et confits."],
       storage="Se garde 1 semaine au réfrigérateur en pot, et 3 mois au congélateur.")

recipe("bouillon-poulet-maison", "Bouillon de poulet maison",
       "Un bouillon doré à partir de cuisses de poulet, de légumes et d'herbes, mijoté une heure et demie puis filtré. La viande effilochée sert ensuite pour une salade, une soupe ou des wraps.",
       8, 15, 90, ["boulangerie", "mijote", "batch-cooking", "economique"],
       ["poulet-cuisse 2 piece", "carotte 2 piece", "oignon 1 piece", "poireau 1 piece", "celeri-branche 80 g", "laurier 2 piece",
        "thym 2 g", "eau 2500 ml", "sel 8 g", "poivre ?"],
       ["Mettre les cuisses de poulet dans un grand faitout avec l'eau froide et porter à frémissement, en retirant l'écume.",
        "Ajouter les légumes en gros morceaux, le laurier, le thym et le sel.",
        "Cuire 1 heure 30 à feu doux, à couvert à moitié, sans faire bouillir.",
        "Retirer le poulet, filtrer le bouillon et effilocher la viande pour un autre plat.",
        "Laisser refroidir, puis réfrigérer et retirer la graisse figée en surface si on le veut plus léger."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur en portions ; la viande effilochée, 3 jours au réfrigérateur.")

recipe("houmous-maison", "Houmous maison",
       "Un houmous crémeux aux pois chiches, au citron et à l'ail. Faute de tahin, on mixe des graines de sésame grillées à sec : le goût est proche, la texture un peu plus rustique.",
       6, 10, 3, ["boulangerie", "express", "monde", "economique"],
       ["pois-chiche 400 g | égouttés · en sec : env. 160 g, trempés 12 h puis cuits 1 h 30", "graine-sesame 30 g",
        "jus-citron 3 tbsp", "ail 1 piece", "huile-olive 4 tbsp", "cumin 1 g", "eau 3 tbsp | froide", "sel ?"],
       ["Griller les graines de sésame à sec dans une poêle, 2 à 3 minutes, jusqu'à ce qu'elles soient blondes et parfumées.",
        "Les mixer seules avec une cuillère d'huile, jusqu'à une pâte grossière.",
        "Ajouter les pois chiches, le jus de citron, l'ail, le cumin, le reste d'huile et l'eau froide, puis mixer 3 minutes, jusqu'à ce que le houmous soit lisse et crémeux.",
        "Saler, détendre avec un peu d'eau si besoin et servir avec un filet d'huile."],
       storage="Se garde 4 jours au réfrigérateur, couvert d'un filet d'huile.")
