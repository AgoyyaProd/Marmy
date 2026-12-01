import type { Metadata } from "next";
import { notFound, redirect } from "next/navigation";
import { connection } from "next/server";
import { Suspense } from "react";
import { HouseholdRecipeForm } from "@/components/recipes/household-recipe-form";
import { PageHeader } from "@/components/ui/page-header";
import { PageSkeleton } from "@/components/ui/skeleton";
import { getOptionalContext } from "@/server/modules/auth/session";
import {
  getHouseholdRecipeForEdit,
  getRecipeIngredientOptions,
} from "@/server/modules/recipes/household";

export const metadata: Metadata = { title: "Modifier la recette", robots: { index: false } };

export default function EditRecipePage({ params }: PageProps<"/recipes/[slug]/modifier">) {
  return (
    <div className="flex flex-col gap-7">
      <PageHeader title="Modifier la recette" decor="half" />
      <Suspense fallback={<PageSkeleton rows={4} />}>
        <EditRecipe params={params} />
      </Suspense>
    </div>
  );
}

async function EditRecipe({ params }: Pick<PageProps<"/recipes/[slug]/modifier">, "params">) {
  await connection();
  const { slug } = await params;
  if (!/^foyer-[0-9a-f]{32}$/.test(slug)) notFound();
  const context = await getOptionalContext();
  if (!context) redirect(`/login?next=/recipes/${slug}/modifier`);
  const [recipe, options] = await Promise.all([
    getHouseholdRecipeForEdit(slug),
    getRecipeIngredientOptions(),
  ]);
  if (!recipe) notFound();
  return <HouseholdRecipeForm isNew={false} options={options} initial={recipe} />;
}
