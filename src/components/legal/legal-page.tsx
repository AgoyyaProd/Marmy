import Link from "next/link";
import type { ReactNode } from "react";
import { PageHeader } from "@/components/ui/page-header";
import { LEGAL_UPDATED_AT } from "@/lib/legal";

export const LEGAL_LINKS = [
  { href: "/mentions-legales", label: "Mentions légales" },
  { href: "/confidentialite", label: "Confidentialité" },
  { href: "/cgu", label: "CGU" },
] as const;

/** Page de texte légal : en-tête, date de mise à jour, sections lisibles, liens croisés. */
export function LegalPage({
  title,
  description,
  current,
  children,
}: {
  title: string;
  description: string;
  current: (typeof LEGAL_LINKS)[number]["href"];
  children: ReactNode;
}) {
  return (
    <div className="flex flex-col gap-8">
      <PageHeader title={title} description={description} decor="leaf" />
      <article className="text-foreground [&_h2]:font-display mx-auto flex w-full max-w-3xl flex-col gap-8 pb-10 leading-relaxed [&_a]:underline [&_a]:underline-offset-2 [&_h2]:text-xl [&_h2]:font-semibold [&_li]:ml-5 [&_li]:list-disc [&_section]:flex [&_section]:flex-col [&_section]:gap-3 [&_ul]:flex [&_ul]:flex-col [&_ul]:gap-1.5">
        <p className="text-muted text-sm">Dernière mise à jour : {LEGAL_UPDATED_AT}</p>
        {children}
        <nav
          aria-label="Textes légaux"
          className="border-border text-muted flex flex-wrap gap-x-6 gap-y-2 border-t pt-6 text-sm"
        >
          {LEGAL_LINKS.filter((l) => l.href !== current).map((l) => (
            <Link key={l.href} href={l.href}>
              {l.label}
            </Link>
          ))}
        </nav>
      </article>
    </div>
  );
}

/** Valeur légale pas encore renseignée : visible, jamais inventée. */
export function Missing({ children }: { children: ReactNode }) {
  return <span className="text-accent font-semibold">[à compléter : {children}]</span>;
}
