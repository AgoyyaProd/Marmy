"use client";

import { usePathname } from "next/navigation";
import { useEffect, useRef } from "react";

/** La coquille défile-t-elle elle-même (téléphone, espace membre : voir globals.css) ? */
function scrollingShell(): HTMLElement | null {
  const shell = document.querySelector<HTMLElement>(".app-shell");
  return shell && getComputedStyle(shell).overflowY === "auto" ? shell : null;
}

const key = () => `${location.pathname}${location.search}`;

/**
 * Quand c'est la coquille qui défile (et non la fenêtre), le navigateur ne gère plus la
 * position : une nouvelle page s'ouvre en haut, et le retour arrière retrouve la position
 * qu'avait la page.
 */
export function ShellScroll() {
  const pathname = usePathname();
  const positions = useRef(new Map<string, number>());
  const lastPop = useRef(0);
  /** Remise en haut faite ici : ne pas l'enregistrer comme position de la page. */
  const resetting = useRef(false);

  useEffect(() => {
    let timers: number[] = [];
    // Retour arrière ou avant : la page peut finir de s'afficher un peu après (cache du
    // routeur, chargement en flux), on réessaie quelques fois.
    const onPop = () => {
      // Lien vers une ancre de la page (#preferences) : le navigateur s'en charge.
      if (location.hash) return;
      lastPop.current = Date.now();
      timers.forEach((t) => window.clearTimeout(t));
      const target = positions.current.get(key()) ?? 0;
      timers = [0, 60, 150, 300, 600, 1000].map((ms) =>
        window.setTimeout(() => {
          const shell = scrollingShell();
          if (shell && Math.abs(shell.scrollTop - target) > 1) shell.scrollTop = target;
        }, ms),
      );
    };
    const onScroll = (e: Event) => {
      const shell = e.target as HTMLElement;
      if (resetting.current || !shell.classList?.contains("app-shell")) return;
      positions.current.set(key(), shell.scrollTop);
    };
    window.addEventListener("popstate", onPop);
    document.addEventListener("scroll", onScroll, { capture: true, passive: true });
    return () => {
      timers.forEach((t) => window.clearTimeout(t));
      window.removeEventListener("popstate", onPop);
      document.removeEventListener("scroll", onScroll, { capture: true });
    };
  }, []);

  // Nouvelle page (lien, onglet) : en haut. Pas après un retour arrière, géré ci-dessus.
  useEffect(() => {
    const shell = scrollingShell();
    if (!shell || location.hash || Date.now() - lastPop.current < 1500) return;
    resetting.current = true;
    shell.scrollTop = 0;
    // L'évènement de défilement arrive à l'image suivante.
    const frame = window.requestAnimationFrame(() =>
      window.requestAnimationFrame(() => {
        resetting.current = false;
      }),
    );
    return () => window.cancelAnimationFrame(frame);
  }, [pathname]);

  return null;
}
