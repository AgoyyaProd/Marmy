import { describe, expect, it } from "vitest";
import {
  fiberNeedBonus,
  generatePlan,
  isRich,
  richCap,
  worldCap,
  randomReplacement,
  isMainDish,
  suggestReplacements,
  varietyKeys,
  type PlanCandidate,
  lightness,
  profileBonus,
} from "@/domain/planning";

/** Coût par portion en euros -> millièmes de centime. */
const eur = (euros: number) => Math.round(euros * 100_000);

function candidate(id: string, over: Partial<PlanCandidate> = {}): PlanCandidate {
  return {
    id,
    costPerServingMillicents: eur(2),
    missingPrices: 0,
    priorityUses: 0,
    stockCoverage: 0,
    varietyKeys: [],
    ...over,
  };
}

const catalog: PlanCandidate[] = [
  candidate("a-pates-1", { varietyKeys: ["feculent:pates"], costPerServingMillicents: eur(1) }),
  candidate("b-pates-2", { varietyKeys: ["feculent:pates"], costPerServingMillicents: eur(1) }),
  candidate("c-pates-3", { varietyKeys: ["feculent:pates"], costPerServingMillicents: eur(1) }),
  candidate("d-riz", { varietyKeys: ["feculent:riz"], costPerServingMillicents: eur(2) }),
  candidate("e-poisson", { varietyKeys: ["proteine:poisson"], costPerServingMillicents: eur(5) }),
  candidate("f-boeuf", { varietyKeys: ["proteine:boeuf"], costPerServingMillicents: eur(6) }),
  candidate("g-soupe", { costPerServingMillicents: eur(1.5) }),
  candidate("h-sans-prix", { costPerServingMillicents: null }),
];

const base = { mealCount: 4, people: 2, budgetCents: null, locked: [], seed: 1 };

/** Part des menus (sur 300 graines) qui contiennent la recette `id`. */
function share(
  pool: readonly PlanCandidate[],
  req: Partial<Parameters<typeof generatePlan>[1]>,
  id: string,
): number {
  let hits = 0;
  for (let seed = 0; seed < 300; seed += 1) {
    const { entries } = generatePlan(pool, { ...base, ...req, seed });
    if (entries.some((e) => e.recipeId === id)) hits += 1;
  }
  return hits / 300;
}

describe("générateur de menu", () => {
  it("est déterministe : même demande, même graine, même menu (quel que soit l'ordre reçu)", () => {
    const first = generatePlan(catalog, base);
    const second = generatePlan([...catalog].reverse(), base);
    expect(second).toEqual(first);
    expect(first.entries).toHaveLength(4);
  });

  it("une autre graine peut proposer un autre menu", () => {
    const menus = new Set(
      [1, 2, 3, 4, 5, 6].map((seed) =>
        generatePlan(catalog, { ...base, seed })
          .entries.map((e) => e.recipeId)
          .sort()
          .join(","),
      ),
    );
    expect(menus.size).toBeGreaterThan(1);
  });

  it("pas de doublon, et au plus 2 plats de la même famille", () => {
    for (let seed = 0; seed < 20; seed += 1) {
      const { entries } = generatePlan(catalog, { ...base, mealCount: 6, seed });
      const ids = entries.map((e) => e.recipeId);
      expect(new Set(ids).size).toBe(ids.length);
      expect(ids.filter((id) => id.includes("pates")).length).toBeLessThanOrEqual(2);
    }
  });

  it("les portions suivent le nombre de personnes", () => {
    const { entries } = generatePlan(catalog, { ...base, people: 3 });
    expect(entries.every((e) => e.servings === 3 && !e.locked)).toBe(true);
  });

  it("respecte le budget quand c'est possible (coût de tout le menu)", () => {
    for (let seed = 0; seed < 20; seed += 1) {
      // 4 repas × 2 personnes, 14 € : impossible avec le bœuf ou le poisson.
      const result = generatePlan(catalog, { ...base, budgetCents: 1400, seed });
      expect(result.status).toBe("ok");
      expect(result.knownMillicents).toBeLessThanOrEqual(1400 * 1000);
      expect(result.unpricedEntries).toBe(0);
    }
  });

  it("budget impossible : le menu le moins cher, signalé comme dépassant", () => {
    const result = generatePlan(catalog, { ...base, budgetCents: 500 });
    expect(result.status).toBe("over_budget");
    expect(result.entries.map((e) => e.recipeId)).not.toContain("f-boeuf");
  });

  it("un plat sans prix n'est choisi qu'en dernier recours quand il y a un budget", () => {
    const result = generatePlan(catalog, { ...base, mealCount: 7, budgetCents: 100_000 });
    const ids = result.entries.map((e) => e.recipeId);
    expect(ids).not.toContain("h-sans-prix");
    expect(result.unpricedEntries).toBe(0);
  });

  it("garde les plats verrouillés et les compte dans le budget", () => {
    const result = generatePlan(catalog, {
      ...base,
      budgetCents: 2000,
      locked: [{ recipeId: "f-boeuf", servings: 2 }],
    });
    expect(result.entries[0]).toEqual({ recipeId: "f-boeuf", servings: 2, locked: true });
    expect(result.entries).toHaveLength(4);
    expect(result.knownMillicents).toBeLessThanOrEqual(2000 * 1000);
  });

  it("privilégie (sans l'imposer) les plats qui utilisent les produits à consommer", () => {
    const withPriority = catalog.map((c) => (c.id === "e-poisson" ? { ...c, priorityUses: 2 } : c));
    const p = share(withPriority, { mealCount: 1 }, "e-poisson");
    expect(p).toBeGreaterThan(0.6);
    expect(p).toBeLessThan(1);
    expect(share(catalog, { mealCount: 1 }, "e-poisson")).toBeLessThan(0.3);
  });

  it("n'utilise pas les recettes exclues ; signale un catalogue trop petit", () => {
    const result = generatePlan(catalog.slice(0, 3), {
      ...base,
      mealCount: 4,
      excludeRecipeIds: ["a-pates-1"],
    });
    expect(result.entries.map((e) => e.recipeId).sort()).toEqual(["b-pates-2", "c-pates-3"]);
    expect(result.status).toBe("not_enough_recipes");
  });

  it("relâche la variété plutôt que de laisser un repas vide", () => {
    const onlyPasta = catalog.slice(0, 3);
    const result = generatePlan(onlyPasta, { ...base, mealCount: 3 });
    expect(result.entries).toHaveLength(3);
    expect(result.status).toBe("ok");
  });

  it("un plat au prix partiel compte son minimum connu et est signalé incomplet", () => {
    const partial = catalog.map((c) => (c.id === "g-soupe" ? { ...c, missingPrices: 1 } : c));
    const result = generatePlan(partial, {
      ...base,
      mealCount: 1,
      locked: [{ recipeId: "g-soupe", servings: 2 }],
    });
    expect(result.knownMillicents).toBe(eur(3));
    expect(result.unpricedEntries).toBe(1);
  });

  it("refuse les demandes invalides", () => {
    expect(() => generatePlan(catalog, { ...base, mealCount: 0 })).toThrow();
    expect(() => generatePlan(catalog, { ...base, people: 21 })).toThrow();
    expect(() =>
      generatePlan(catalog, {
        ...base,
        mealCount: 1,
        locked: [
          { recipeId: "d-riz", servings: 2 },
          { recipeId: "g-soupe", servings: 2 },
        ],
      }),
    ).toThrow();
  });
});

describe("remplacement d'un plat", () => {
  const entries = [
    { recipeId: "a-pates-1", servings: 2, locked: false },
    { recipeId: "b-pates-2", servings: 2, locked: false },
    { recipeId: "f-boeuf", servings: 2, locked: false },
  ];

  it("propose des plats absents du menu qui respectent la variété", () => {
    const ids = suggestReplacements(catalog, entries, 2, {
      people: 2,
      budgetCents: null,
      seed: 1,
      limit: 10,
    });
    expect(ids).not.toContain("a-pates-1");
    expect(ids).not.toContain("f-boeuf");
    // Déjà deux plats de pâtes ailleurs dans le menu.
    expect(ids).not.toContain("c-pates-3");
  });

  it("met d'abord ceux qui tiennent dans le budget", () => {
    // Autres plats : 2 × 1 € × 2 pers = 4 € ; budget 8 € -> il reste 4 € pour 2 portions.
    const ids = suggestReplacements(catalog, entries, 2, { people: 2, budgetCents: 800, seed: 3 });
    expect(ids).toHaveLength(3);
    expect(ids.slice(0, 2).sort()).toEqual(["d-riz", "g-soupe"]);
  });
});

describe("familles et types de plats", () => {
  it("déduit les familles des ingrédients", () => {
    expect(varietyKeys(["pates", "lardon", "oeuf", "parmesan"])).toEqual([
      "feculent:pates",
      "proteine:oeuf",
      "proteine:porc",
    ]);
  });

  it("un dessert ou un petit-déjeuner n'est pas un repas principal", () => {
    expect(isMainDish(["plat", "four"])).toBe(true);
    expect(isMainDish(["soupe"])).toBe(true);
    expect(isMainDish(["dessert", "four"])).toBe(false);
    expect(isMainDish(["petit-dejeuner", "dessert", "poele"])).toBe(false);
  });
});

describe("favoris et historique", () => {
  const plain = ["p1", "p2", "p3", "p4", "p5", "p6"].map((id) => candidate(id));

  it("un favori sort bien plus souvent, sans être garanti", () => {
    const withFav = plain.map((c) => (c.id === "p6" ? { ...c, favorite: true } : c));
    const fav = share(withFav, { mealCount: 2 }, "p6");
    const other = share(withFav, { mealCount: 2 }, "p1");
    expect(fav).toBeGreaterThan(2 * other);
    expect(fav).toBeLessThan(1);
    expect(other).toBeGreaterThan(0);
  });

  it("espacement : un plat servi il y a 4 semaines ou moins ne revient pas, sauf favori", () => {
    const history = { p1: 2, p2: 4 };
    expect(share(plain, { mealCount: 2, history }, "p1")).toBe(0);
    expect(share(plain, { mealCount: 2, history }, "p2")).toBe(0);
    const withFav = plain.map((c) => (c.id === "p1" ? { ...c, favorite: true } : c));
    expect(share(withFav, { mealCount: 2, history }, "p1")).toBeGreaterThan(0);
    // Sans autre choix, le menu se remplit quand même.
    const ids = generatePlan(plain.slice(0, 2), { ...base, mealCount: 2, history, seed: 1 })
      .entries.map((e) => e.recipeId)
      .sort();
    expect(ids).toEqual(["p1", "p2"]);
  });

  it("mémoire progressive : au-delà de l'espacement, un plat récent sort moins qu'un ancien", () => {
    const history = { p1: 5, p2: 7, p3: 9 };
    const two = share(plain, { mealCount: 2, history }, "p1");
    const four = share(plain, { mealCount: 2, history }, "p2");
    const old = share(plain, { mealCount: 2, history }, "p3");
    expect(two).toBeLessThan(four);
    expect(four).toBeLessThan(old);
    expect(two).toBeGreaterThan(0);
  });

  it("un plat écarté avec « Changer » a moins de chances", () => {
    expect(share(plain, { mealCount: 2, skippedRecipeIds: ["p1"] }, "p1")).toBeLessThan(
      share(plain, { mealCount: 2 }, "p1"),
    );
  });

  it("découverte : au moins un plat jamais servi dans chaque nouveau menu", () => {
    const pool = plain.map((c) => (c.id === "p4" ? { ...c, novel: true } : c));
    for (let seed = 0; seed < 30; seed += 1) {
      const ids = generatePlan(pool, { ...base, mealCount: 3, seed }).entries.map(
        (e) => e.recipeId,
      );
      expect(ids).toContain("p4");
    }
  });

  it("objectif de protéines : les plats qui l'atteignent sortent plus souvent", () => {
    const pool = [
      candidate("leger", { proteinPerServing: 12 }),
      candidate("proteine", { proteinPerServing: 34 }),
      candidate("inconnu", { proteinPerServing: null }),
    ];
    const profile = { proteinTargetG: 30 };
    expect(share(pool, { mealCount: 1, profile }, "proteine")).toBeGreaterThan(0.5);
    expect(share(pool, { mealCount: 1, profile }, "leger")).toBeGreaterThan(0);
    // Sans objectif : pas de préférence.
    expect(share(pool, { mealCount: 1 }, "proteine")).toBeLessThan(0.5);
  });

  it("évite les plats des semaines précédentes tant qu'il reste d'autres choix", () => {
    const recentRecipeIds = ["p1", "p2", "p3"];
    for (let seed = 0; seed < 20; seed += 1) {
      const ids = generatePlan(plain, { ...base, mealCount: 3, seed, recentRecipeIds }).entries.map(
        (e) => e.recipeId,
      );
      expect(ids.sort()).toEqual(["p4", "p5", "p6"]);
    }
  });

  it("reprend des plats récents s'il n'y a pas assez d'autres recettes", () => {
    const result = generatePlan(plain, {
      ...base,
      mealCount: 5,
      recentRecipeIds: ["p1", "p2", "p3"],
    });
    expect(result.entries).toHaveLength(5);
    expect(result.status).toBe("ok");
  });

  it("un favori récent reste évité si d'autres plats sont possibles", () => {
    const withFav = plain.map((c) => (c.id === "p1" ? { ...c, favorite: true } : c));
    const ids = generatePlan(withFav, {
      ...base,
      mealCount: 3,
      recentRecipeIds: ["p1"],
    }).entries.map((e) => e.recipeId);
    expect(ids).not.toContain("p1");
  });

  it("les remplacements proposent d'abord des plats non récents", () => {
    const entries = [{ recipeId: "p1", servings: 2, locked: false }];
    const ids = suggestReplacements(plain, entries, 0, {
      people: 2,
      budgetCents: null,
      seed: 3,
      limit: 3,
      recentRecipeIds: ["p2", "p3", "p4"],
    });
    expect(ids.slice(0, 2).sort()).toEqual(["p5", "p6"]);
  });
});

describe("profil alimentaire", () => {
  const meat = ["m1", "m2", "m3", "m4"].map((id) =>
    candidate(id, { hasMeat: true, priorityUses: 2 }),
  );
  const veggie = ["v1", "v2", "v3", "v4"].map((id) => candidate(id));

  it("flexitarien : au plus un plat sur trois avec viande, même si la viande est prioritaire", () => {
    for (let seed = 0; seed < 10; seed += 1) {
      const result = generatePlan([...meat, ...veggie], {
        ...base,
        mealCount: 6,
        seed,
        profile: { style: "flexitarien" },
      });
      const meats = result.entries.filter((e) => e.recipeId.startsWith("m")).length;
      expect(meats).toBeLessThanOrEqual(2);
      expect(result.entries).toHaveLength(6);
    }
  });

  it("flexitarien : complète avec de la viande plutôt que laisser des repas vides", () => {
    const result = generatePlan([...meat, candidate("v1")], {
      ...base,
      mealCount: 4,
      profile: { style: "flexitarien" },
    });
    expect(result.entries).toHaveLength(4);
  });

  it("objectif rapide : les plats de 30 min sortent plus souvent", () => {
    const pool = [candidate("lent", { totalMinutes: 90 }), candidate("vite", { totalMinutes: 20 })];
    const p = share(pool, { mealCount: 1, profile: { objectives: ["rapide"] } }, "vite");
    expect(p).toBeGreaterThan(0.6);
    expect(p).toBeLessThan(1);
  });

  it("objectif découvrir : un plat jamais fait sort plus souvent", () => {
    const pool = [candidate("connu"), candidate("nouveau", { novel: true })];
    const p = share(pool, { mealCount: 1, profile: { objectives: ["decouvrir"] } }, "nouveau");
    expect(p).toBeGreaterThan(0.6);
    expect(p).toBeLessThan(1);
  });

  it("objectif plus de légumes : favorise les plats riches en végétaux", () => {
    const pool = [candidate("pauvre", { plantCount: 0 }), candidate("riche", { plantCount: 4 })];
    const p = share(pool, { mealCount: 1, profile: { objectives: ["plus_legumes"] } }, "riche");
    expect(p).toBeGreaterThan(0.6);
    expect(p).toBeLessThan(1);
  });
});

describe("garde-manger sur la semaine", () => {
  // Trois plats autour de la même courgette du frigo, un plat avec les poivrons, un plat sans
  // rien du frigo : le menu de deux plats doit couvrir les deux produits.
  const fresh = (id: string, ids: string[]) =>
    candidate(id, { freshUses: ids.length, freshIds: ids });
  const pool = [
    fresh("courgette-1", ["courgette"]),
    fresh("courgette-2", ["courgette"]),
    fresh("courgette-3", ["courgette"]),
    fresh("poivron", ["poivron"]),
    candidate("rien"),
  ];

  it("un produit déjà utilisé rapporte moins : le menu couvre plus de produits", () => {
    const covered = (candidates: readonly PlanCandidate[]) => {
      let both = 0;
      for (let seed = 0; seed < 300; seed += 1) {
        const ids = generatePlan(candidates, { ...base, mealCount: 2, seed }).entries.map(
          (e) => e.recipeId,
        );
        if (ids.includes("poivron") && ids.some((id) => id.startsWith("courgette"))) both += 1;
      }
      return both / 300;
    };
    // Même pool noté plat par plat (sans les identifiants) : la courgette compte à chaque fois.
    const alone = pool.map((c) => ({ ...c, freshIds: undefined }));
    expect(covered(pool)).toBeGreaterThan(covered(alone) + 0.1);
  });

  it("deux découvertes dans un menu de cinq repas ou plus", () => {
    const many = Array.from({ length: 12 }, (_, i) =>
      candidate(`p${String(i).padStart(2, "0")}`, { novel: i >= 10 }),
    );
    for (let seed = 0; seed < 30; seed += 1) {
      const ids = generatePlan(many, { ...base, mealCount: 5, seed }).entries.map(
        (e) => e.recipeId,
      );
      expect(ids).toEqual(expect.arrayContaining(["p10", "p11"]));
    }
  });
});

describe("objectif manger plus léger", () => {
  it("classe les portions selon le type de recette", () => {
    expect(lightness("plat", 480)).toBe(1);
    expect(lightness("plat", 620)).toBe(0);
    expect(lightness("plat", 820)).toBe(-1);
    expect(lightness("drink", 120)).toBe(1);
    expect(lightness("dessert", 400)).toBe(-1);
    expect(lightness("plat", null)).toBe(0);
  });

  it("fait passer les plats légers devant, surtout riches en protéines", () => {
    const base = {
      id: "x",
      costPerServingMillicents: 100_000,
      missingPrices: 0,
      priorityUses: 0,
      stockCoverage: 0,
      varietyKeys: [],
    };
    const on = new Set(["manger_leger"] as const);
    const light = profileBonus({ ...base, lightness: 1, proteinPerServing: 20 }, on, 0);
    const lean = profileBonus({ ...base, lightness: 1, proteinPerServing: 35 }, on, 0);
    const heavy = profileBonus({ ...base, lightness: -1 }, on, 0);
    expect(lean).toBeGreaterThan(light);
    expect(light).toBeGreaterThan(0);
    expect(heavy).toBeLessThan(0);
    expect(profileBonus({ ...base, lightness: -1 }, new Set(), 0)).toBe(0);
  });
});

describe("cuisines du monde", () => {
  const world = ["w1", "w2", "w3", "w4", "w5", "w6"].map((id) =>
    candidate(id, { world: true, favorite: true, priorityUses: 2 }),
  );
  const local = ["l1", "l2", "l3", "l4", "l5", "l6"].map((id) => candidate(id));
  const count = (ids: { recipeId: string }[]) =>
    ids.filter((e) => e.recipeId.startsWith("w")).length;

  it("worldCap : un au plus, un tiers, ou sans limite", () => {
    expect(worldCap(7, "rare")).toBe(1);
    expect(worldCap(7, "some")).toBe(3);
    expect(worldCap(4, "some")).toBe(2);
    expect(worldCap(7, "often")).toBe(Infinity);
  });

  it("« parfois » par défaut : au plus un tiers des repas, même favoris", () => {
    for (let seed = 0; seed < 20; seed += 1) {
      const result = generatePlan([...world, ...local], { ...base, mealCount: 7, seed });
      expect(count(result.entries)).toBeLessThanOrEqual(3);
      expect(result.entries).toHaveLength(7);
    }
  });

  it("« rarement » : un seul plat du monde", () => {
    for (let seed = 0; seed < 20; seed += 1) {
      const result = generatePlan([...world, ...local], {
        ...base,
        mealCount: 7,
        worldCuisine: "rare",
        seed,
      });
      expect(count(result.entries)).toBeLessThanOrEqual(1);
    }
  });

  it("« souvent » : les favoris du monde passent sans limite", () => {
    const counts = Array.from({ length: 20 }, (_, seed) =>
      count(
        generatePlan([...world, ...local], { ...base, mealCount: 7, worldCuisine: "often", seed })
          .entries,
      ),
    );
    expect(Math.max(...counts)).toBeGreaterThan(3);
  });

  it("« Changer » : pas de plat du monde quand la limite est atteinte", () => {
    const entries = ["w1", "l1", "l2", "l3"].map((recipeId) => ({
      recipeId,
      servings: 2,
      locked: false,
    }));
    for (let seed = 1; seed <= 30; seed += 1) {
      let x = seed;
      const random = () => (x = (x * 9301 + 49297) % 233280) / 233280;
      const pick = randomReplacement([...world, ...local], entries, 1, {
        people: 2,
        budgetCents: null,
        worldCuisine: "rare",
        random,
      });
      expect(pick?.startsWith("w")).toBe(false);
    }
  });

  it("« Changer » un plat du monde : il peut laisser la place à un autre du monde", () => {
    const entries = ["w1", "l1"].map((recipeId) => ({ recipeId, servings: 2, locked: false }));
    const picks = Array.from({ length: 30 }, (_, seed) => {
      let x = seed + 1;
      const random = () => (x = (x * 9301 + 49297) % 233280) / 233280;
      return randomReplacement(world, entries, 0, {
        people: 2,
        budgetCents: null,
        worldCuisine: "rare",
        random,
      });
    });
    expect(picks.every((p) => p?.startsWith("w"))).toBe(true);
  });

  it("complète avec des plats du monde plutôt que laisser des repas vides", () => {
    const result = generatePlan([...world, candidate("l1")], {
      ...base,
      mealCount: 4,
      worldCuisine: "rare",
    });
    expect(result.entries).toHaveLength(4);
  });
});

describe("équilibre de la semaine", () => {
  const rich = ["r1", "r2", "r3", "r4", "r5"].map((id) =>
    candidate(id, { rich: true, favorite: true, priorityUses: 2 }),
  );
  const plain = ["p1", "p2", "p3", "p4", "p5", "p6"].map((id) => candidate(id));

  it("isRich : plus de 850 kcal ou plus de 10 g de graisses saturées", () => {
    expect(isRich(900, 4)).toBe(true);
    expect(isRich(600, 12)).toBe(true);
    expect(isRich(850, 10)).toBe(false);
    expect(isRich(null, null)).toBe(false);
    expect(richCap(4)).toBe(1);
    expect(richCap(7)).toBe(2);
  });

  it("au plus deux plats riches sur une semaine de 7 repas, même favoris", () => {
    for (let seed = 0; seed < 20; seed += 1) {
      const result = generatePlan([...rich, ...plain], { ...base, mealCount: 7, seed });
      const count = result.entries.filter((e) => e.recipeId.startsWith("r")).length;
      expect(count).toBeLessThanOrEqual(2);
      expect(result.entries).toHaveLength(7);
    }
  });

  it("un plat riche gardé à la main compte, mais reste au menu", () => {
    const result = generatePlan([...rich, ...plain], {
      ...base,
      mealCount: 4,
      locked: [{ recipeId: "r1", servings: 2 }],
    });
    expect(result.entries[0]).toMatchObject({ recipeId: "r1", locked: true });
    expect(result.entries.filter((e) => e.recipeId.startsWith("r"))).toHaveLength(1);
  });

  it("complète avec des plats riches plutôt que laisser des repas vides", () => {
    const result = generatePlan([...rich, candidate("p1")], { ...base, mealCount: 4 });
    expect(result.entries).toHaveLength(4);
  });

  it("fiberNeedBonus : favorise les fibres seulement quand la semaine en manque", () => {
    const fibre = candidate("f", { fiberPerServing: 9 });
    const low = candidate("l", { fiberPerServing: 3 });
    const high = candidate("h", { fiberPerServing: 10 });
    expect(fiberNeedBonus(fibre, [low, low])).toBeGreaterThan(0);
    expect(fiberNeedBonus(fibre, [high, low])).toBe(0);
    expect(fiberNeedBonus(fibre, [])).toBe(0);
    expect(fiberNeedBonus(low, [low])).toBe(0);
  });
});
