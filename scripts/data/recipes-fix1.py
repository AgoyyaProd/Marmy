# Première correction de recettes publiées — exécutée par scripts/generate-recipes-fix1.py.
# Desserts italiens du lot 57 : chaque recette avait un ingrédient remplacé faute d'être au
# référentiel (café, marsala, pignons, amaretti, romarin, biscuits à la cuillère). Les
# ingrédients sont ajoutés et la recette d'origine est rétablie, sans garniture ajoutée.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

recipe("tiramisu-classique-cafe-mascarpone", "Tiramisu classique au café et au mascarpone",
       "Le tiramisu de Trévise tel qu'on le fait en Italie : des biscuits à la cuillère trempés dans un café serré, en couches avec une crème mousseuse de mascarpone, de jaunes et de blancs montés, sous une pluie de cacao amer. Le marsala dans le café est facultatif.",
       8, 30, 0, ["dessert", "sans-cuisson", "monde"],
       ["mascarpone 500 g", "oeuf 4 piece | jaunes et blancs séparés", "sucre 100 g", "biscuit-cuillere 300 g",
        "cafe 300 ml | serré, refroidi", "marsala 4 cl ? | dans le café", "cacao 15 g"],
       ["Préparer le café, y ajouter le marsala si on en met, et le laisser refroidir complètement dans une assiette creuse.",
        "Fouetter les jaunes avec le sucre, 4 minutes, jusqu'à ce qu'ils blanchissent et forment un ruban, puis ajouter le mascarpone et fouetter jusqu'à une crème lisse.",
        "Monter les blancs en neige ferme et les incorporer délicatement à la crème en trois fois, en soulevant la masse.",
        "Tremper rapidement chaque biscuit dans le café, une seconde de chaque côté, et monter dans un plat une couche de biscuits puis une couche de crème, deux fois, en finissant par la crème.",
        "Couvrir et garder au moins 6 heures au frais, puis saupoudrer de cacao au tamis juste avant de servir."],
       rest=360,
       storage="Se garde 2 jours au réfrigérateur ; les œufs sont crus, à préparer avec des œufs très frais.",
       old_slug="tiramisu-fraises-biscuits-cuillere-maison")

recipe("zabaione-marsala-fraises", "Zabaione au marsala et aux fraises",
       "La crème mousseuse des trattorias, fouettée minute au bain-marie : des jaunes d'œufs et du sucre montés avec du marsala jusqu'à devenir une mousse tiède et légère, versée sur des fraises.",
       4, 15, 10, ["dessert", "monde"],
       ["oeuf 4 piece | les jaunes", "sucre 70 g", "marsala 8 cl", "fraise 400 g", "sucre-glace 10 g", "jus-citron 1 tbsp"],
       ["Couper les fraises et les mélanger avec le sucre glace et le jus de citron.",
        "Fouetter les jaunes et le sucre dans un saladier, 2 minutes, jusqu'à ce qu'ils blanchissent.",
        "Poser le saladier sur une casserole d'eau frémissante et ajouter le marsala petit à petit en fouettant sans arrêt.",
        "Fouetter 8 minutes, jusqu'à ce que la crème triple de volume, soit mousseuse et laisse un ruban.",
        "Répartir les fraises dans des coupes et verser le zabaione tiède par-dessus ; servir aussitôt."],
       storage="Se sert tout de suite ; il retombe en refroidissant.",
       old_slug="zabaione-vin-blanc-fraises")

recipe("torta-della-nonna-creme-citron-pignons", "Torta della nonna, tarte à la crème pâtissière au citron et aux pignons",
       "La « tarte de la grand-mère » des pâtisseries toscanes : deux couches de pâte sablée enfermant une crème pâtissière parfumée au citron, couverte de pignons et de sucre glace.",
       8, 40, 40, ["dessert", "four", "monde"],
       ["farine 340 g | dont 40 g pour la crème", "beurre 150 g | froid", "sucre 200 g | dont 100 g pour la crème", "oeuf 5 piece | dont 3 jaunes pour la crème",
        "lait 500 ml", "citron 1 piece | le zeste", "levure-chimique 4 g", "pignon 50 g", "sucre-glace 15 g"],
       ["Sabler la plus grande partie de la farine avec le beurre et la levure, ajouter une partie du sucre et deux œufs, rassembler et garder 30 minutes au frais.",
        "Chauffer le lait avec le zeste ; fouetter les trois jaunes avec le reste du sucre et de la farine, verser le lait chaud dessus, et cuire 3 minutes en fouettant, jusqu'à ce que la crème épaississe ; la laisser refroidir filmée au contact.",
        "Préchauffer le four à 170 °C ; foncer un moule avec un peu plus de la moitié de la pâte et le garnir de crème.",
        "Couvrir du reste de pâte étalée, souder les bords, piquer et parsemer de pignons en les enfonçant légèrement.",
        "Cuire 40 minutes, jusqu'à ce que la tarte soit bien dorée et les pignons blonds, laisser refroidir et saupoudrer de sucre glace."],
       rest=60,
       storage="Se garde 3 jours au réfrigérateur.",
       old_slug="torta-della-nonna-creme-citron-amandes")

recipe("pesche-ripiene-peches-farcies-amaretti-cacao", "Pesche ripiene, pêches farcies aux amaretti et au cacao",
       "Le dessert d'été du Piémont : des demi-pêches creusées, garnies d'une farce de leur chair, d'amaretti émiettés, de cacao, de sucre et de jaune d'œuf, rôties au four au vin blanc jusqu'à être fondantes.",
       4, 20, 35, ["dessert", "four", "monde"],
       ["peche 4 piece | bien mûres", "amaretti 100 g", "cacao 10 g", "sucre 30 g", "oeuf 1 piece | le jaune", "beurre 20 g", "vin-blanc 100 ml"],
       ["Préchauffer le four à 180 °C ; couper les pêches en deux, retirer le noyau et creuser un peu la chair.",
        "Émietter les amaretti, en gardant quelques morceaux pour le dessus, et les écraser avec la chair prélevée, le cacao, le sucre et le jaune, jusqu'à une farce épaisse.",
        "Garnir les demi-pêches, les poser dans un plat beurré et les parsemer des morceaux d'amaretti gardés et de noisettes de beurre.",
        "Verser le vin au fond du plat et cuire 30 à 35 minutes, jusqu'à ce que les pêches soient tendres et la farce dorée.",
        "Servir tièdes ou froides, arrosées du jus de cuisson."],
       storage="Se gardent 2 jours au réfrigérateur ; se mangent aussi froides.",
       old_slug="pesche-ripiene-peches-farcies-amandes-cacao")

recipe("castagnaccio-chataigne-pignons-noix-romarin", "Castagnaccio, galette toscane à la farine de châtaigne, aux pignons, aux noix et au romarin",
       "Le gâteau d'automne des montagnes de Toscane, sans sucre ajouté ni œuf : une pâte fine de farine de châtaigne, d'eau et d'huile d'olive, parsemée de raisins secs, de pignons, de noix et d'aiguilles de romarin, cuite jusqu'à ce que le dessus se craquelle.",
       8, 15, 35, ["dessert", "four", "monde"],
       ["farine-chataigne 300 g", "eau 400 ml", "huile-olive 4 tbsp", "raisin-sec 50 g", "pignon 30 g", "noix 40 g", "romarin 2 g | les aiguilles",
        "sel 1 g"],
       ["Préchauffer le four à 190 °C ; tremper les raisins 10 minutes dans l'eau tiède et les égoutter.",
        "Fouetter la farine de châtaigne tamisée avec l'eau froide versée petit à petit, le sel et la moitié de l'huile, jusqu'à une pâte fluide et lisse.",
        "Ajouter la moitié des raisins et verser dans un moule huilé sur une épaisseur d'un doigt.",
        "Parsemer du reste des raisins, des pignons, des noix, des aiguilles de romarin et du reste d'huile.",
        "Cuire 30 à 35 minutes, jusqu'à ce que le dessus soit craquelé, et servir tiède."],
       storage="Se garde 3 jours à température ambiante, couvert.",
       old_slug="castagnaccio-farine-chataigne-raisins-noix")
