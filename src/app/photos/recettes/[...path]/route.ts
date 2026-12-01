import { RECIPE_PHOTO_BUCKET } from "@/server/modules/recipes/household";
import { createSupabaseServerClient } from "@/server/supabase/server";

const PATH = /^[0-9a-f-]{36}\/[0-9a-f-]{36}\/[a-z0-9-]{8,64}\.(webp|jpg)$/;

/**
 * Photo d'une recette du foyer, servie depuis le stockage privé avec la session du visiteur :
 * la RLS du stockage (0109) réserve la lecture aux membres du foyer. Le nom de fichier change
 * à chaque nouvelle photo : la réponse peut rester en cache (privé) longtemps.
 */
export async function GET(_req: Request, ctx: { params: Promise<{ path: string[] }> }) {
  const { path } = await ctx.params;
  const name = path.join("/");
  if (!PATH.test(name)) return new Response("Introuvable", { status: 404 });
  const supabase = await createSupabaseServerClient();
  const { data, error } = await supabase.storage.from(RECIPE_PHOTO_BUCKET).download(name);
  if (error || !data) return new Response("Introuvable", { status: 404 });
  return new Response(data, {
    headers: {
      "Content-Type": name.endsWith(".jpg") ? "image/jpeg" : "image/webp",
      "Cache-Control": "private, max-age=31536000, immutable",
      "X-Content-Type-Options": "nosniff",
    },
  });
}
