import type { ReactNode } from "react";
import { SiteShell } from "@/components/layout/site-shell";

/** Textes légaux, ouverts à tous : coquille membre ou visiteur selon la session. */
export default function LegalLayout({ children }: { children: ReactNode }) {
  return <SiteShell>{children}</SiteShell>;
}
