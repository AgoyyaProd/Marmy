# Trente-deuxième lot de recettes originales — exécuté par scripts/generate-recipes-lot32.py.
# Boissons (nouvelle case du menu, 0125 : tag « boisson ») et quelques douceurs, inspirées des
# idées proposées par le foyer (jus, smoothies, milkshakes, lait au cacao) puis déclinées :
# recettes écrites ici, sans reprendre quantités, étapes ni textes.
# Comparées au catalogue : les smoothies, le milkshake et le chocolat chaud existants reçoivent
# le tag « boisson » au lieu d'être refaits ; ni omelette ni pancakes en plus (déjà là).
# Un ingrédient ajouté : pastèque.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

recipe("limonade-framboise-citron-vert", "Limonade maison à la framboise et au citron vert",
       "Des framboises écrasées avec un peu de sucre et beaucoup de citron vert, allongées d'eau bien fraîche et filtrées. Rose, acidulée et peu sucrée.",
       2, 8, 0, ["boisson", "sans-cuisson", "express"],
       ["framboise 150 g | fraîches ou surgelées", "citron-vert 2 piece", "sucre 20 g", "eau 500 ml | bien froide",
        "menthe ?"],
       ["Presser un citron vert et couper l'autre en fines rondelles.",
        "Mixer les framboises avec le sucre, le jus de citron vert et un fond d'eau, 30 secondes, jusqu'à une purée lisse.",
        "Filtrer à travers une passoire fine en appuyant avec une cuillère pour retirer les pépins.",
        "Allonger avec le reste d'eau froide, goûter, et servir avec les rondelles de citron vert et la menthe."],
       storage="Se garde 24 heures au réfrigérateur dans une bouteille fermée.")

recipe("jus-pasteque-fraise-menthe", "Jus de pastèque, fraise et menthe",
       "De la pastèque bien froide mixée avec des fraises, un trait de citron vert et quelques feuilles de menthe. Très désaltérant, idéal l'été.",
       2, 6, 0, ["boisson", "sans-cuisson", "express"],
       ["pasteque 500 g | sans peau", "fraise 150 g", "jus-citron-vert 1 tbsp", "menthe 5 g"],
       ["Couper la pastèque en morceaux en retirant les pépins noirs, et équeuter les fraises.",
        "Mixer la pastèque, les fraises, le jus de citron vert et la menthe 30 à 45 secondes, jusqu'à ce que ce soit lisse.",
        "Filtrer pour un jus plus fluide, et servir très frais."],
       storage="Se garde 24 heures au réfrigérateur ; secouer avant de servir.")

recipe("jus-vert-pomme-concombre-epinards-gingembre", "Jus vert pomme, concombre, épinards et gingembre",
       "Une pomme acidulée, du concombre, une poignée d'épinards et un morceau de gingembre, mixés avec un peu d'eau et de citron. Vert vif, frais et un peu piquant.",
       2, 8, 0, ["boisson", "sans-cuisson", "express"],
       ["pomme 2 piece | acidulées", "concombre 0.5 piece", "epinard 40 g", "gingembre 5 g", "jus-citron 1 tbsp",
        "eau 200 ml"],
       ["Laver les pommes et le concombre, retirer le cœur des pommes et tout couper en morceaux.",
        "Mixer avec les épinards, le gingembre épluché, le jus de citron et l'eau 60 secondes, jusqu'à ce que ce soit lisse.",
        "Filtrer à travers une passoire fine en appuyant bien, et servir frais."],
       storage="Se garde 24 heures au réfrigérateur dans une bouteille fermée ; il se sépare un peu, secouer avant de boire.")

recipe("jus-carotte-orange-gingembre", "Jus de carotte, orange et gingembre",
       "Des carottes mixées avec du jus d'orange pressée et du gingembre frais, filtrées pour un jus velouté et vitaminé.",
       2, 10, 0, ["boisson", "sans-cuisson", "express", "economique"],
       ["carotte 3 piece", "orange 3 piece", "gingembre 10 g", "jus-citron 1 tbsp", "eau 100 ml"],
       ["Éplucher les carottes et les couper en petits tronçons ; presser les oranges.",
        "Mixer les carottes avec le jus d'orange, le gingembre épluché, le jus de citron et l'eau 60 à 90 secondes, jusqu'à ce que ce soit très lisse.",
        "Filtrer à travers une passoire fine en appuyant bien, et servir frais."],
       storage="Se garde 24 heures au réfrigérateur dans une bouteille fermée ; secouer avant de boire.")

recipe("lassi-mangue-citron-vert", "Lassi à la mangue et au citron vert",
       "La boisson indienne au yaourt : de la mangue bien mûre mixée avec du yaourt nature, un peu de lait, du citron vert et une pointe de miel. Épais et parfumé.",
       2, 6, 0, ["boisson", "petit-dejeuner", "sans-cuisson", "monde", "express"],
       ["mangue 1 piece | bien mûre", "yaourt 2 piece | nature", "lait 150 ml", "jus-citron-vert 1 tsp", "miel 10 g ?",
        "cannelle ?"],
       ["Éplucher la mangue et couper la chair en morceaux autour du noyau.",
        "Mixer la mangue avec les yaourts, le lait, le jus de citron vert et le miel 40 secondes, jusqu'à ce que ce soit lisse et mousseux.",
        "Servir bien frais, saupoudré d'une pincée de cannelle."],
       storage="Se garde 24 heures au réfrigérateur ; mélanger avant de servir.")

recipe("golden-latte-curcuma-gingembre", "Lait d'or au curcuma, gingembre et cannelle",
       "Le golden latte : du lait chauffé doucement avec du curcuma, du gingembre frais, de la cannelle et une pointe de poivre, adouci au miel. Doré et réconfortant.",
       2, 3, 6, ["boisson", "express", "economique", "monde"],
       ["lait 500 ml | ou boisson végétale", "curcuma 2 g", "gingembre 5 g", "cannelle 1 g", "miel 15 g", "poivre ?"],
       ["Chauffer le lait avec le curcuma, le gingembre râpé, la cannelle et une pincée de poivre, 5 minutes à feu doux en fouettant, sans laisser bouillir.",
        "Hors du feu, ajouter le miel et fouetter vivement pour faire mousser.",
        "Filtrer si on veut retirer le gingembre, et servir chaud."],
       storage="Se garde 24 heures au réfrigérateur ; réchauffer doucement.")

recipe("citronnade-gingembre-miel", "Citronnade au gingembre et au miel, chaude ou froide",
       "Du citron pressé, du gingembre infusé et du miel : à boire chaud en hiver comme une tisane, ou froid avec des glaçons. Se prépare en grande carafe.",
       4, 5, 10, ["boisson", "economique"],
       ["citron 2 piece", "gingembre 20 g", "miel 40 g", "eau 800 ml", "menthe ?"],
       ["Éplucher le gingembre et le couper en fines lamelles.",
        "Porter l'eau à frémissement avec le gingembre et laisser infuser 10 minutes hors du feu.",
        "Ajouter le jus des citrons et le miel, et mélanger jusqu'à ce que le miel soit dissous.",
        "Servir chaud, ou laisser refroidir et servir avec des glaçons et de la menthe."],
       storage="Se garde 3 jours au réfrigérateur dans une carafe fermée.")

recipe("smoothie-ananas-coco-banane", "Smoothie ananas, coco et banane",
       "Le goût d'une piña colada, sans alcool : de l'ananas frais, une banane, du lait de coco et un trait de citron vert, mixés avec des glaçons.",
       2, 6, 0, ["boisson", "petit-dejeuner", "sans-cuisson", "express"],
       ["ananas 0.5 piece", "banane 1 piece", "lait-coco 100 ml", "lait 150 ml", "jus-citron-vert 1 tbsp"],
       ["Éplucher l'ananas, retirer le cœur et couper la chair en morceaux ; couper la banane en rondelles.",
        "Mixer l'ananas, la banane, le lait de coco, le lait et le jus de citron vert avec quelques glaçons, 45 secondes, jusqu'à ce que ce soit lisse.",
        "Servir aussitôt, bien frais."],
       storage="Se garde 12 heures au réfrigérateur ; secouer avant de boire.")

recipe("smoothie-vert-kiwi-banane-epinards", "Smoothie vert kiwi, banane et épinards",
       "Deux kiwis, une banane et une poignée d'épinards qu'on ne goûte pas, mixés avec du lait et un peu de miel. Une façon douce de commencer la journée avec des légumes.",
       2, 6, 0, ["boisson", "petit-dejeuner", "sans-cuisson", "express"],
       ["kiwi 2 piece", "banane 1 piece", "epinard 40 g", "lait 250 ml", "miel 10 g ?"],
       ["Éplucher les kiwis et la banane et les couper en morceaux.",
        "Verser le lait dans le blender, puis ajouter les fruits, les épinards et le miel.",
        "Mixer 45 à 60 secondes, jusqu'à ce qu'il ne reste aucun morceau de feuille, et servir frais."],
       storage="Se garde 12 heures au réfrigérateur ; secouer avant de boire.")

recipe("milkshake-fraise-vanille", "Milkshake fraise et vanille",
       "Des fraises bien mûres, du lait, du fromage blanc et de la vanille, mixés jusqu'à ce que ce soit mousseux. Le milkshake rose, sans glace et peu sucré.",
       2, 5, 0, ["boisson", "petit-dejeuner", "sans-cuisson", "express"],
       ["fraise 200 g", "lait 300 ml", "fromage-blanc 100 g", "extrait-vanille 1 tsp", "sucre 10 g ?"],
       ["Équeuter les fraises et les couper en deux.",
        "Mixer le lait, le fromage blanc, la vanille, le sucre et les fraises 40 secondes, jusqu'à ce que ce soit lisse et mousseux.",
        "Servir aussitôt, bien frais."],
       storage="Se garde 12 heures au réfrigérateur ; secouer avant de boire.")

recipe("eau-aromatisee-concombre-citron-menthe", "Eau aromatisée au concombre, citron et menthe",
       "Une grande carafe d'eau fraîche où infusent des rondelles de concombre et de citron et quelques feuilles de menthe. Sans sucre, pour boire plus dans la journée.",
       4, 5, 0, ["boisson", "sans-cuisson", "express", "economique"],
       ["eau 1000 ml", "concombre 0.5 piece", "citron 1 piece", "menthe 5 g"],
       ["Couper le concombre et le citron en fines rondelles.",
        "Les mettre dans une carafe avec les feuilles de menthe et couvrir d'eau froide.",
        "Laisser infuser au moins 30 minutes au réfrigérateur avant de servir."],
       storage="Se garde 24 heures au réfrigérateur ; retirer le citron au-delà pour éviter l'amertume.")

recipe("chia-pudding-coco-mangue", "Chia pudding coco et mangue",
       "Des graines de chia gonflées toute la nuit dans du lait de coco et du lait, servies avec de la mangue fraîche. Préparé la veille, prêt au réveil.",
       2, 8, 0, ["petit-dejeuner", "sans-cuisson", "batch-cooking"],
       ["graine-chia 40 g", "lait-coco 150 ml", "lait 150 ml", "miel 15 g", "mangue 1 piece",
        "jus-citron-vert 1 tsp ?"],
       ["Mélanger les graines de chia, le lait de coco, le lait et le miel dans un bocal.",
        "Mélanger à nouveau après 5 minutes pour éviter les grumeaux, puis couvrir et laisser au réfrigérateur toute la nuit, jusqu'à une texture de crème épaisse.",
        "Au moment de servir, couper la mangue en dés, l'arroser de citron vert et la poser sur le pudding."],
       storage="Se garde 3 jours au réfrigérateur en bocaux fermés, sans la mangue.")

recipe("cookies-avoine-banane-chocolat", "Cookies moelleux avoine, banane et chocolat",
       "Des cookies à base de banane écrasée et de flocons d'avoine, sans beurre ni sucre ajouté, avec des éclats de chocolat noir. Moelleux et prêts en vingt minutes.",
       12, 10, 12, ["dessert", "four", "economique", "anti-gaspi"],
       ["banane 2 piece | très mûres", "flocon-avoine 150 g", "chocolat-noir 50 g", "beurre-cacahuete 30 g",
        "cannelle 1 g", "sel ?"],
       ["Préchauffer le four à 180 °C et couvrir une plaque de papier cuisson.",
        "Écraser les bananes à la fourchette avec le beurre de cacahuète jusqu'à une purée.",
        "Ajouter les flocons, la cannelle, une pincée de sel et le chocolat haché, et mélanger.",
        "Former douze petits tas aplatis sur la plaque.",
        "Cuire 10 à 12 minutes, jusqu'à ce que les bords soient dorés ; ils durcissent un peu en refroidissant."],
       storage="Se gardent 4 jours dans une boîte fermée.")

recipe("barres-avoine-miel-amandes-raisins", "Barres de céréales avoine, miel, amandes et raisins",
       "Des barres maison aux flocons d'avoine, amandes et raisins secs liés au miel et au beurre de cacahuète, à peine cuites. Pour le goûter ou un dessert à emporter.",
       10, 10, 20, ["dessert", "four", "batch-cooking", "lunch-box"],
       ["flocon-avoine 200 g", "amande 60 g | concassées", "raisin-sec 50 g", "miel 80 g", "beurre-cacahuete 60 g",
        "beurre 20 g", "cannelle 1 g", "sel ?"],
       ["Préchauffer le four à 170 °C et chemiser un moule carré de papier cuisson.",
        "Faire fondre le miel, le beurre de cacahuète et le beurre 2 minutes à feu doux, jusqu'à ce que ce soit lisse.",
        "Mélanger avec les flocons, les amandes, les raisins, la cannelle et une pincée de sel.",
        "Tasser fermement dans le moule avec le dos d'une cuillère.",
        "Cuire 18 à 20 minutes, jusqu'à ce que les bords soient dorés, puis laisser refroidir complètement avant de couper en barres."],
       storage="Se gardent 1 semaine dans une boîte fermée.")
