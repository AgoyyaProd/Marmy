"use client";

import { useEffect } from "react";

const FIELD = "input, textarea, select, [contenteditable='true']";
/** Champs qui ouvrent le clavier (pas les cases à cocher ni les boutons radio). */
const TYPING_FIELD =
  "input:not([type='checkbox'], [type='radio'], [type='range'], [type='button'], [type='submit']), textarea, [contenteditable='true']";

/**
 * iPhone (surtout l'appli installée) : Safari laisse parfois la zone d'affichage décalée
 * (après le clavier, un défilement rapide, un retour dans l'appli). Les éléments fixes du bas
 * (barre d'onglets, total des courses) remontent alors au milieu de l'écran.
 *
 * Trois parades, pour les éléments marqués « vv-fixed » (voir globals.css) :
 *  1. `--vv-shift` : écart entre le bas de la zone réellement visible (visualViewport) et le
 *     bas de la zone de mise en page ; quand Safari se trompe, on redescend les éléments fixes
 *     d'autant, à chaque défilement ou redimensionnement ;
 *  2. `data-keyboard` sur <html> tant qu'un champ de saisie a le focus : les barres du bas se
 *     cachent au lieu de flotter au-dessus du clavier ;
 *  3. à la fermeture du clavier, la page est recalée sur sa propre position de défilement :
 *     Safari recalcule alors la zone d'affichage.
 */
export function ViewportFix() {
  useEffect(() => {
    const vv = window.visualViewport;
    const root = document.documentElement;
    let timer: number | undefined;
    let frame = 0;

    const measure = () => {
      frame = 0;
      if (!vv || vv.scale > 1.01) {
        root.style.removeProperty("--vv-shift");
        return;
      }
      // Bas visible plus bas que le bas de mise en page : Safari s'est trompé, on compense.
      // Clavier ouvert (bas visible plus haut) : rien, les barres sont alors cachées.
      const shift = Math.round(vv.offsetTop + vv.height - window.innerHeight);
      if (shift > 1) root.style.setProperty("--vv-shift", `${shift}px`);
      else root.style.removeProperty("--vv-shift");
    };
    const schedule = () => {
      if (!frame) frame = window.requestAnimationFrame(measure);
    };

    const typing = () => Boolean(document.activeElement?.matches(TYPING_FIELD));
    const syncKeyboard = () => {
      if (typing()) root.setAttribute("data-keyboard", "");
      else root.removeAttribute("data-keyboard");
    };

    const realign = () => {
      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        syncKeyboard();
        schedule();
        if (document.activeElement?.matches(FIELD)) return;
        // Zoom volontaire (pincement) : on ne touche à rien.
        if (vv && vv.scale > 1.01) return;
        window.scrollTo({ top: window.scrollY, left: 0, behavior: "instant" });
        schedule();
      }, 120);
    };

    const onFocusIn = () => syncKeyboard();
    const onFocusOut = (e: FocusEvent) => {
      if ((e.target as Element | null)?.matches?.(FIELD)) realign();
    };
    const onVisible = () => {
      if (document.visibilityState === "visible") realign();
    };

    document.addEventListener("focusin", onFocusIn);
    document.addEventListener("focusout", onFocusOut);
    document.addEventListener("visibilitychange", onVisible);
    vv?.addEventListener("resize", realign);
    vv?.addEventListener("resize", schedule);
    vv?.addEventListener("scroll", schedule);
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("orientationchange", realign);
    window.addEventListener("pageshow", realign);
    schedule();
    return () => {
      window.clearTimeout(timer);
      if (frame) window.cancelAnimationFrame(frame);
      document.removeEventListener("focusin", onFocusIn);
      document.removeEventListener("focusout", onFocusOut);
      document.removeEventListener("visibilitychange", onVisible);
      vv?.removeEventListener("resize", realign);
      vv?.removeEventListener("resize", schedule);
      vv?.removeEventListener("scroll", schedule);
      window.removeEventListener("scroll", schedule);
      window.removeEventListener("orientationchange", realign);
      window.removeEventListener("pageshow", realign);
      root.removeAttribute("data-keyboard");
      root.style.removeProperty("--vv-shift");
    };
  }, []);

  return null;
}
