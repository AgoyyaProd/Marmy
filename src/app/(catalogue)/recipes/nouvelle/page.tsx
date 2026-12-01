import { randomUUID } from "node:crypto";
import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { connection } from "next/server";
import { Suspense } from "react";
import { HouseholdRecipeForm } from "@/components/recipes/household-recipe-form";
import { PageHeader } from "@/components/ui/page-header";
import { PageSkeleton } from "@/components/ui/skeleton";
import { getOptionalContext } from "@/server/modules/auth/session";
import { getRecipeIngredientOptions } from "@/server/modules/recipes/household";

export const metadata: Metadata = { title: "Nouvelle recette", robots: { index: false } };

export default function NewRecipePage() {
  return (
    <div className="flex flex-col gap-7">
      <PageHeader
        title="Nouvelle recette"
        decor="half"
        description="Une recette de ton foyer, visible seulement par ses membres et proposée dans tes menus."
      />
      <Suspense fallback={<PageSkeleton rows={4} />}>
        <NewRecipe />
      </Suspense>
    </div>
  );
}

async function NewRecipe() {
  await connection();
  const context = await getOptionalContext();
  if (!context) redirect("/login?next=/recipes/nouvelle");
  if (!context.household) return <p className="text-muted">Aucun foyer actif.</p>;
  const options = await getRecipeIngredientOptions();
  return (
    <HouseholdRecipeForm
      isNew
      options={options}
      initial={{
        id: randomUUID(),
        title: "",
        description: "",
        dish: "plat",
        servings: Math.min(Math.max(context.household.people_count ?? 2, 1), 20),
        prepMinutes: 15,
        cookMinutes: 0,
        restMinutes: 0,
        imagePath: null,
        lines: [],
        steps: [""],
      }}
    />
  );
}
