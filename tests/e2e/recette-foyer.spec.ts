import { expect, test } from "@playwright/test";

/**
 * Recette du foyer de bout en bout, photo comprise (stockage réel) : création, affichage de la
 * photo, suppression. Seul test qui écrit : il efface ce qu'il crée, même en cas d'échec.
 * Une seule fois (ordinateur), pour ne pas créer deux recettes en parallèle.
 */
test("recette du foyer avec photo : créer, voir, supprimer", async ({ page }, info) => {
  test.skip(info.project.name !== "ordinateur", "une seule fois");
  const title = `Recette de test ${Date.now()}`;
  let slug: string | null = null;
  try {
    await page.goto("/recipes/nouvelle");
    await page.getByLabel("Nom de la recette").fill(title);
    await page.getByLabel("Cuisson (min)").fill("15");
    const add = page.getByLabel("Ajouter un ingrédient");
    await add.fill("riz");
    await page.getByRole("option", { name: "Riz", exact: true }).first().click();
    await page.getByLabel("Quantité").first().fill("200");
    await page.getByLabel("Étape 1", { exact: true }).fill("Cuire le riz à l'eau bouillante.");

    const chooser = page.waitForEvent("filechooser");
    await page.getByRole("button", { name: /Choisir dans la galerie/ }).click();
    await (await chooser).setFiles("tests/e2e/fixtures-plat.jpg");
    await expect(page.locator('img[alt="Photo de la recette"]')).toBeVisible({ timeout: 20_000 });

    await page.getByRole("button", { name: "Enregistrer la recette" }).click();
    await page.waitForURL(/\/recipes\/foyer-[0-9a-f]{32}$/, { timeout: 30_000 });
    slug = new URL(page.url()).pathname.split("/").pop()!;
    await expect(page.getByRole("heading", { level: 1, name: title })).toBeVisible();
    await expect(page.getByText("Recette de mon foyer")).toBeVisible();

    // La photo est bien servie depuis le stockage privé, avec la session.
    const photo = page.locator(`img[alt="${title}"]`).first();
    await expect(photo).toBeVisible();
    const src = await photo.getAttribute("src");
    expect(src).toMatch(/^\/photos\/recettes\//);
    const res = await page.request.get(src!);
    expect(res.status()).toBe(200);
    expect(res.headers()["content-type"]).toMatch(/^image\/(webp|jpeg)$/);
    await page.screenshot({ path: info.outputPath("recette-foyer.png") });

    await page.getByRole("button", { name: "Supprimer", exact: true }).click();
    await page.getByRole("button", { name: "Supprimer la recette" }).click();
    await page.waitForURL(/\/recipes\?mes-recettes=1/);
    slug = null;
    // Photo effacée avec la recette.
    expect((await page.request.get(src!)).status()).toBe(404);
  } finally {
    if (slug) {
      await page.goto(`/recipes/${slug}`);
      await page.getByRole("button", { name: "Supprimer", exact: true }).click();
      await page.getByRole("button", { name: "Supprimer la recette" }).click();
      await page.waitForURL(/\/recipes\?mes-recettes=1/);
    }
  }
});
