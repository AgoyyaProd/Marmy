import type { Metadata } from "next";
import Link from "next/link";
import { buttonClasses } from "@/components/ui/button";
import { PageHeader } from "@/components/ui/page-header";

export const metadata: Metadata = {
  title: "Compte supprimé",
  robots: { index: false },
};

/** Après la suppression du compte (voir deleteAccountAction). */
export default function CompteSupprimePage() {
  return (
    <div className="flex flex-col gap-8">
      <PageHeader
        title="Ton compte a été supprimé"
        description="Ton compte et tes données personnelles ont été effacés."
        decor="leaf"
      />
      <div className="mx-auto flex w-full max-w-3xl flex-col items-start gap-4 pb-10">
        <p>
          Merci d&apos;avoir cuisiné avec Marmy. Les recettes restent consultables librement, et tu
          peux recréer un compte quand tu veux.
        </p>
        <div className="flex flex-wrap gap-2">
          <Link href="/recipes" className={buttonClasses("primary")}>
            Voir les recettes
          </Link>
          <Link href="/" className={buttonClasses("secondary")}>
            Accueil
          </Link>
        </div>
      </div>
    </div>
  );
}
