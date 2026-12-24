# Trente-troisième lot de recettes originales — exécuté par scripts/generate-recipes-lot33.py.
# Boulangerie et bases (tag « boulangerie ») : pains, pâtes et sauces faits maison, que les
# plats du catalogue achètent tout faits. Ils ne sont pas proposés seuls au menu : on les
# ajoute « à côté », ou on les cuisine d'avance. Comparés au catalogue : pain maison, pain de
# mie, brioche, focaccia, naans, pitas, pains burger, pâtes brisée et à pizza existent déjà.
# Étapes : une action par étape, temps et repère visuel ; aucune quantité dans le texte.

recipe("pain-complet-maison", "Pain complet maison",
       "Un pain à la farine complète et à la farine blanche, avec une pointe de miel pour la croûte. Une seule pousse longue, sans pétrissage compliqué.",
       8, 20, 40, ["boulangerie", "four", "economique"],
       ["farine-complete 300 g", "farine 200 g", "eau 340 ml | tiède", "levure-boulangere 7 g", "miel 10 g", "sel 10 g"],
       ["Délayer la levure et le miel dans l'eau tiède.",
        "Mélanger les farines et le sel, verser l'eau et pétrir 8 minutes, jusqu'à une pâte souple qui colle encore un peu.",
        "Couvrir et laisser lever 1 heure 30 au chaud, jusqu'à ce que la pâte double de volume.",
        "Dégazer, façonner en boule ou dans un moule, et laisser lever encore 45 minutes.",
        "Préchauffer le four à 230 °C avec un bol d'eau dans le bas, entailler le dessus et cuire 35 à 40 minutes, jusqu'à ce que le pain sonne creux quand on tape dessous.",
        "Laisser refroidir sur une grille au moins 30 minutes avant de couper."],
       rest=135,
       storage="Se garde 3 jours dans un torchon, ou 2 mois au congélateur en tranches.")

recipe("baguettes-maison", "Baguettes maison",
       "Des baguettes croustillantes à la pâte simple (farine, eau, levure, sel), avec une pousse lente qui leur donne du goût. Trois baguettes par fournée.",
       6, 25, 22, ["boulangerie", "four", "economique"],
       ["farine 500 g", "eau 350 ml | fraîche", "levure-boulangere 4 g", "sel 10 g"],
       ["Mélanger la farine, la levure et l'eau, puis laisser reposer 20 minutes.",
        "Ajouter le sel et pétrir 10 minutes, jusqu'à une pâte lisse et élastique.",
        "Couvrir et laisser lever 2 heures, en rabattant la pâte sur elle-même toutes les 30 minutes.",
        "Diviser en trois, façonner en boudins longs et poser sur une plaque farinée ; laisser lever 45 minutes.",
        "Préchauffer le four à 250 °C avec un bol d'eau dans le bas, entailler les baguettes en biais et cuire 20 à 22 minutes, jusqu'à une croûte bien dorée."],
       rest=185,
       storage="Meilleures le jour même ; se congèlent 1 mois et se raniment 5 minutes au four.")

recipe("bagels-maison", "Bagels maison",
       "De vrais bagels : une pâte ferme façonnée en anneaux, pochée quelques secondes dans l'eau bouillante puis cuite au four, avec des graines de sésame. Moelleux dedans, brillants dehors.",
       8, 30, 22, ["boulangerie", "four", "monde"],
       ["farine 500 g", "eau 280 ml | tiède", "levure-boulangere 7 g", "sucre 15 g", "sel 10 g", "miel 20 g | pour l'eau de pochage",
        "oeuf 1 piece | pour dorer", "graine-sesame 20 g"],
       ["Mélanger la farine, la levure, le sucre, le sel et l'eau, puis pétrir 10 minutes, jusqu'à une pâte ferme et lisse.",
        "Couvrir et laisser lever 1 heure, jusqu'à ce que la pâte double.",
        "Diviser en huit boules, percer chacune au centre avec le doigt et étirer en anneau ; laisser reposer 20 minutes.",
        "Préchauffer le four à 220 °C et porter une grande casserole d'eau à ébullition avec le miel.",
        "Pocher les bagels 30 secondes de chaque côté, les égoutter sur une plaque, les dorer à l'œuf et les parsemer de sésame.",
        "Cuire 20 à 22 minutes, jusqu'à ce qu'ils soient bien dorés."],
       rest=80,
       storage="Se gardent 2 jours dans un sac, ou 2 mois au congélateur coupés en deux.")

recipe("muffins-anglais-maison", "Muffins anglais maison",
       "Les petits pains plats des egg muffins, cuits à la poêle : une pâte au lait, découpée en disques roulés dans la semoule, dorés à feu doux. À ouvrir à la fourchette et à toaster.",
       8, 25, 16, ["boulangerie", "poele", "monde"],
       ["farine 400 g", "lait 260 ml | tiède", "levure-boulangere 7 g", "beurre 25 g | mou", "sucre 10 g", "sel 7 g",
        "semoule 30 g | pour rouler"],
       ["Mélanger la farine, la levure, le sucre, le sel, le lait tiède et le beurre, puis pétrir 8 minutes, jusqu'à une pâte souple.",
        "Couvrir et laisser lever 1 heure, jusqu'à ce que la pâte double.",
        "Étaler sur 2 cm d'épaisseur, découper huit disques et les rouler dans la semoule ; laisser lever 30 minutes.",
        "Cuire dans une poêle à fond épais à feu doux, 7 à 8 minutes de chaque côté, jusqu'à ce qu'ils soient dorés et sonnent creux.",
        "Laisser refroidir sur une grille avant de les ouvrir."],
       rest=90,
       storage="Se gardent 3 jours dans un sac, ou 2 mois au congélateur.")

recipe("tortillas-ble-maison", "Tortillas de blé maison",
       "Des galettes souples pour les wraps et fajitas, avec seulement de la farine, de l'eau tiède, un peu d'huile et du sel, cuites une minute à la poêle sèche.",
       8, 20, 12, ["boulangerie", "poele", "monde", "economique"],
       ["farine 300 g", "eau 170 ml | tiède", "huile-olive 3 tbsp", "sel 5 g"],
       ["Mélanger la farine et le sel, ajouter l'huile et l'eau tiède, puis pétrir 5 minutes, jusqu'à une pâte lisse.",
        "Couvrir et laisser reposer 30 minutes pour que la pâte se détende.",
        "Diviser en huit boules et étaler chacune très finement au rouleau.",
        "Cuire dans une poêle sèche bien chaude, 40 secondes de chaque côté, jusqu'à ce que des bulles dorées apparaissent.",
        "Empiler les tortillas dans un torchon propre pour qu'elles restent souples."],
       rest=30,
       storage="Se gardent 3 jours au réfrigérateur dans un sac, ou 2 mois au congélateur séparées par du papier.")

recipe("gressins-parmesan-romarin", "Gressins au parmesan et aux herbes",
       "De longs bâtonnets de pain croquants au parmesan et aux herbes, pour l'apéritif ou à côté d'une soupe. Une pâte à pizza simple, roulée finement.",
       20, 25, 15, ["boulangerie", "four", "monde"],
       ["farine 250 g", "eau 140 ml | tiède", "levure-boulangere 4 g", "huile-olive 3 tbsp", "parmesan 40 g | râpé",
        "herbes-provence 2 g", "sel 5 g"],
       ["Mélanger la farine, la levure, le sel, les herbes et le parmesan, ajouter l'huile et l'eau, puis pétrir 5 minutes.",
        "Couvrir et laisser lever 1 heure.",
        "Préchauffer le four à 200 °C ; diviser la pâte en vingt morceaux et rouler chacun en long bâtonnet fin.",
        "Poser sur une plaque, badigeonner d'un peu d'huile et cuire 12 à 15 minutes, jusqu'à ce qu'ils soient dorés et cassants."],
       rest=60,
       storage="Se gardent 1 semaine dans une boîte en fer.")

recipe("petits-pains-au-lait", "Petits pains au lait",
       "Des petits pains moelleux et légèrement sucrés, au lait et au beurre, dorés à l'œuf. Pour le goûter ou le petit-déjeuner, avec du chocolat ou de la confiture.",
       10, 25, 15, ["boulangerie", "four", "petit-dejeuner"],
       ["farine 500 g", "lait 250 ml | tiède", "levure-boulangere 7 g", "beurre 60 g | mou", "sucre 40 g", "oeuf 2 piece | dont 1 pour dorer",
        "sel 7 g"],
       ["Mélanger la farine, la levure, le sucre et le sel, ajouter le lait, un œuf et le beurre, puis pétrir 10 minutes, jusqu'à une pâte souple qui se détache du bol.",
        "Couvrir et laisser lever 1 heure 30, jusqu'à ce que la pâte double.",
        "Diviser en dix boules, les façonner en petits pains allongés et laisser lever 45 minutes sur une plaque.",
        "Préchauffer le four à 180 °C, dorer à l'œuf battu et cuire 12 à 15 minutes, jusqu'à ce qu'ils soient bien dorés."],
       rest=135,
       storage="Se gardent 3 jours dans un sac, ou 2 mois au congélateur.")

recipe("chapelure-maison-pain-rassis", "Chapelure maison au pain rassis",
       "Le pain sec qui reste, séché au four puis mixé : une chapelure fine pour paner, gratiner ou épaissir. Rien ne se perd.",
       10, 5, 15, ["boulangerie", "four", "anti-gaspi", "economique"],
       ["pain 300 g | rassis"],
       ["Préchauffer le four à 150 °C et couper le pain en morceaux.",
        "Étaler sur une plaque et sécher 12 à 15 minutes, jusqu'à ce que les morceaux soient secs et cassants sans brunir.",
        "Laisser refroidir, puis mixer jusqu'à une poudre fine."],
       storage="Se garde 2 mois dans un bocal fermé, au sec.")

recipe("pate-feuilletee-rapide", "Pâte feuilletée rapide",
       "Une pâte feuilletée maison en version express : du beurre très froid en dés, quelques tours au rouleau, et une pâte qui gonfle en feuilles à la cuisson. Pour tartes, feuilletés et galettes.",
       6, 20, 0, ["boulangerie", "economique"],
       ["farine 250 g", "beurre 200 g | très froid", "eau 120 ml | glacée", "sel 4 g"],
       ["Couper le beurre en petits dés et le mélanger à la farine et au sel, sans l'écraser.",
        "Verser l'eau glacée et rassembler grossièrement en boule : il doit rester des morceaux de beurre visibles.",
        "Étaler en rectangle, plier en trois comme une lettre, tourner d'un quart et recommencer ; faire quatre tours en tout.",
        "Envelopper et laisser reposer 1 heure au réfrigérateur avant d'étaler."],
       rest=60,
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("pate-sablee-sucree", "Pâte sablée sucrée",
       "La pâte des tartes aux fruits et au chocolat : farine, beurre, sucre et un œuf, sablée du bout des doigts, croustillante et fondante une fois cuite.",
       6, 15, 0, ["boulangerie", "economique"],
       ["farine 250 g", "beurre 125 g | froid", "sucre 80 g", "oeuf 1 piece", "sel 1 g", "extrait-vanille 1 tsp ?"],
       ["Sabler la farine, le sucre, le sel et le beurre en dés du bout des doigts, jusqu'à obtenir une poudre grossière.",
        "Ajouter l'œuf et la vanille, et rassembler rapidement en boule sans trop travailler.",
        "Aplatir en disque, envelopper et laisser reposer 1 heure au réfrigérateur avant d'étaler."],
       rest=60,
       storage="Se garde 3 jours au réfrigérateur et 3 mois au congélateur.")

recipe("sauce-tomate-maison", "Sauce tomate maison",
       "Une sauce tomate de base, mijotée doucement avec oignon, ail, huile d'olive et herbes. Pour les pâtes, les pizzas, les boulettes ou les lasagnes ; à faire en grande quantité.",
       6, 10, 40, ["boulangerie", "mijote", "batch-cooking", "economique"],
       ["tomate-concassee 800 g", "oignon 1 piece", "ail 2 piece", "huile-olive 3 tbsp", "sucre 5 g", "herbes-provence 2 g",
        "basilic ?", "sel ?", "poivre ?"],
       ["Faire fondre l'oignon haché dans l'huile, 5 minutes à feu moyen, jusqu'à ce qu'il soit translucide.",
        "Ajouter l'ail haché et cuire 1 minute.",
        "Verser les tomates, ajouter le sucre, les herbes, le sel et le poivre, puis mijoter 35 minutes à feu doux en remuant de temps en temps, jusqu'à ce que la sauce épaississe.",
        "Mixer si on la veut lisse, et ajouter le basilic hors du feu."],
       storage="Se garde 5 jours au réfrigérateur et 3 mois au congélateur en portions.")

recipe("bechamel-maison", "Béchamel maison",
       "La sauce blanche des gratins et des lasagnes : beurre, farine et lait chaud fouettés jusqu'à une crème lisse, relevée de muscade.",
       4, 3, 10, ["boulangerie", "express", "economique"],
       ["lait 500 ml", "beurre 40 g", "farine 40 g", "muscade ?", "sel ?", "poivre ?"],
       ["Faire fondre le beurre dans une casserole, ajouter la farine et cuire 1 minute en fouettant, sans laisser colorer.",
        "Verser le lait petit à petit en fouettant sans arrêt pour éviter les grumeaux.",
        "Cuire 5 à 7 minutes à feu moyen en fouettant, jusqu'à ce que la sauce nappe la cuillère.",
        "Saler, poivrer et râper un peu de muscade."],
       storage="Se garde 3 jours au réfrigérateur, film au contact ; se détend avec un peu de lait.")

recipe("pesto-basilic-noix", "Pesto au basilic et aux noix",
       "Un pesto vert maison, avec des noix à la place des pignons : basilic frais, parmesan, ail et huile d'olive mixés en quelques secondes.",
       6, 10, 0, ["boulangerie", "sans-cuisson", "express", "monde"],
       ["basilic 50 g", "noix 40 g", "parmesan 40 g", "ail 1 piece", "huile-olive 100 ml", "sel ?"],
       ["Laver et sécher soigneusement le basilic.",
        "Mixer le basilic, les noix, le parmesan et l'ail par à-coups.",
        "Verser l'huile en filet en mixant, jusqu'à une pâte encore un peu granuleuse, puis saler."],
       storage="Se garde 5 jours au réfrigérateur couvert d'un filet d'huile, ou 3 mois au congélateur en bacs à glaçons.")

recipe("vinaigrette-moutarde-bocal", "Vinaigrette à la moutarde en bocal",
       "Une vinaigrette classique à préparer d'avance dans un bocal : moutarde, vinaigre, huile, sel et poivre, secoués jusqu'à ce qu'elle épaississe.",
       8, 3, 0, ["boulangerie", "sans-cuisson", "express", "economique"],
       ["moutarde 20 g", "vinaigre 40 ml", "huile-tournesol 90 ml", "huile-olive 30 ml", "echalote 1 piece ?", "sel ?", "poivre ?"],
       ["Mettre la moutarde, le vinaigre, le sel, le poivre et l'échalote hachée dans un bocal.",
        "Ajouter les huiles, fermer et secouer vivement 30 secondes, jusqu'à ce que la vinaigrette épaississe."],
       storage="Se garde 1 semaine au réfrigérateur (3 jours avec l'échalote) ; secouer avant de servir.")

recipe("mayonnaise-maison", "Mayonnaise maison",
       "Une mayonnaise montée au fouet ou au mixeur plongeant : un jaune d'œuf, de la moutarde, de l'huile versée en filet et un trait de vinaigre.",
       6, 8, 0, ["boulangerie", "sans-cuisson", "express"],
       ["oeuf 1 piece | le jaune, à température ambiante", "moutarde 10 g", "huile-tournesol 200 ml", "vinaigre 1 tsp", "sel ?", "poivre ?"],
       ["Mélanger le jaune d'œuf et la moutarde dans un bol.",
        "Verser l'huile en mince filet en fouettant sans arrêt, jusqu'à ce que la mayonnaise prenne et devienne épaisse.",
        "Ajouter le vinaigre, le sel et le poivre, et fouetter encore quelques secondes."],
       storage="Œuf cru : se garde 24 heures au réfrigérateur, bien couverte.")

recipe("bouillon-legumes-maison", "Bouillon de légumes maison",
       "Un bouillon clair à base de carottes, poireau, oignon, céleri et herbes, mijoté une heure puis filtré. Pour les soupes, risottos et sauces, sans cube.",
       8, 15, 60, ["boulangerie", "mijote", "batch-cooking", "economique", "anti-gaspi"],
       ["carotte 3 piece", "poireau 1 piece", "oignon 1 piece", "celeri-branche 100 g", "ail 2 piece", "laurier 2 piece",
        "thym 2 g", "eau 2500 ml", "sel 8 g", "poivre ?"],
       ["Laver les légumes et les couper en gros morceaux, sans les éplucher.",
        "Les mettre dans un grand faitout avec l'ail, le laurier, le thym, le sel et l'eau froide.",
        "Porter à frémissement, puis cuire 1 heure à feu doux, à couvert à moitié.",
        "Filtrer en pressant les légumes, goûter et ajuster le sel."],
       storage="Se garde 4 jours au réfrigérateur et 3 mois au congélateur en portions.")

recipe("creme-patissiere-vanille", "Crème pâtissière à la vanille",
       "La crème des choux, tartes aux fruits et millefeuilles : du lait vanillé épaissi avec des jaunes d'œufs, du sucre et de la fécule. Lisse et épaisse.",
       6, 10, 8, ["boulangerie", "economique"],
       ["lait 500 ml", "oeuf 4 piece | les jaunes", "sucre 90 g", "fecule-mais 40 g", "extrait-vanille 2 tsp", "beurre 20 g"],
       ["Chauffer le lait avec la vanille jusqu'à frémissement.",
        "Fouetter les jaunes avec le sucre jusqu'à ce qu'ils blanchissent, puis ajouter la fécule.",
        "Verser le lait chaud sur les jaunes en fouettant, remettre dans la casserole et cuire à feu moyen en fouettant sans arrêt, 2 à 3 minutes après les premiers bouillons, jusqu'à ce que la crème épaississe.",
        "Hors du feu, incorporer le beurre, verser dans un plat et filmer au contact ; laisser refroidir puis réfrigérer."],
       storage="Se garde 2 jours au réfrigérateur, film au contact.")
