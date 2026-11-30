"use client";

import { useEffect } from "react";

const FIELD = "input, textarea, select, [contenteditable='true']";
/** Champs qui ouvrent le clavier (pas les cases à cocher ni les boutons radio). */
const TYPING_FIELD =
  "input:not([type='checkbox'], [type='radio'], [type='range'], [type='button'], [type='submit']), textarea, [contenteditable='true']";

/** Espace membre sur téléphone : c'est la coquille qui défile, la fenêtre reste immobile. */
function shellScrolls(): boolean {
  const shell = document.querySelector(".app-shell");
  return Boolean(shell && getComputedStyle(shell).overflowY === "auto");
}

/**
 * iPhone (surtout l'appli installée) : les éléments fixes du bas (barre d'onglets, total des
 * courses) pouvaient remonter au milieu de l'écran. Sur téléphone, l'espace membre ne fait donc
 * plus défiler la fenêtre mais la coquille (voir globals.css) ; ici :
 *  - `data-keyboard` sur <html> tant qu'un champ de saisie a le focus : les barres du bas se
 *    cachent au lieu de flotter au-dessus du clavier ;
 *  - Safari décale parfois la fenêtre pour montrer le champ sous le clavier : dès que la saisie
 *    est finie (ou au retour dans l'appli), la fenêtre revient en haut, sa seule position
 *    valable. Ailleurs (pages publiques), elle est recalée sur sa propre position.
 */
export function ViewportFix() {
  useEffect(() => {
    const vv = window.visualViewport;
    const root = document.documentElement;
    let timer: number | undefined;

    const typing = () => Boolean(document.activeElement?.matches(TYPING_FIELD));
    const syncKeyboard = () => {
      if (typing()) root.setAttribute("data-keyboard", "");
      else root.removeAttribute("data-keyboard");
    };

    const realign = () => {
      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        syncKeyboard();
        if (typing()) return;
        // Zoom volontaire (pincement) : on ne touche à rien.
        if (vv && vv.scale > 1.01) return;
        if (!shellScrolls()) {
          window.scrollTo({ top: window.scrollY, left: 0, behavior: "instant" });
        } else if (window.scrollY !== 0 || window.scrollX !== 0) {
          window.scrollTo({ top: 0, left: 0, behavior: "instant" });
        }
      }, 120);
    };

    const onFocusIn = () => syncKeyboard();
    const onFocusOut = (e: FocusEvent) => {
      if ((e.target as Element | null)?.matches?.(FIELD)) realign();
    };
    const onVisible = () => {
      if (document.visibilityState === "visible") realign();
    };
    // Fenêtre décalée alors que rien n'est saisi : on la remet en place.
    const onWindowScroll = () => {
      if (!typing() && shellScrolls() && (window.scrollY !== 0 || window.scrollX !== 0)) {
        realign();
      }
    };

    document.addEventListener("focusin", onFocusIn);
    document.addEventListener("focusout", onFocusOut);
    document.addEventListener("visibilitychange", onVisible);
    vv?.addEventListener("resize", realign);
    window.addEventListener("scroll", onWindowScroll, { passive: true });
    window.addEventListener("orientationchange", realign);
    window.addEventListener("pageshow", realign);
    return () => {
      window.clearTimeout(timer);
      document.removeEventListener("focusin", onFocusIn);
      document.removeEventListener("focusout", onFocusOut);
      document.removeEventListener("visibilitychange", onVisible);
      vv?.removeEventListener("resize", realign);
      window.removeEventListener("scroll", onWindowScroll);
      window.removeEventListener("orientationchange", realign);
      window.removeEventListener("pageshow", realign);
      root.removeAttribute("data-keyboard");
    };
  }, []);

  return null;
}
