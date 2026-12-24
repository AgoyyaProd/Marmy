-- 0128 — Prix des ingrédients ajoutés en décembre : catégories Open Prices vérifiées.
--
-- Les lots 30 à 32 avaient laissé ces ingrédients sans source (« none »). Chaque catégorie
-- ci-dessous a été vérifiée le 24/12/2026 sur l'API Open Prices : relevés en euros, en France,
-- depuis juin 2025 (pastèque : 28 relevés au kilo ; noix de coco râpée : 27 sachets ;
-- spaetzle : 34 paquets ; aneth : 27 bottes ; bières blondes : 98 bouteilles). La synchro
-- nocturne calcule ensuite le prix de référence comme pour les autres ingrédients.
-- Bière : « en:lagers » mélange bières de supermarché et bières spéciales, d'où « approximate ».

update public.ingredient_price_sources s
set kind = v.kind, tags = v.tags, approximate = v.approximate
from (values
  ('pasteque', 'raw', array['en:watermelons'], false),
  ('noix-coco-rapee', 'product', array['en:grated-coconut'], false),
  ('spaetzle', 'product', array['en:spatzle'], false),
  ('aneth', 'product', array['en:dill'], false),
  ('biere', 'product', array['en:lagers'], true)
) as v(slug, kind, tags, approximate)
join public.ingredients i on i.slug = v.slug
where s.ingredient_id = i.id;

do $$
begin
  if (select count(*) from public.ingredient_price_sources s join public.ingredients i on i.id = s.ingredient_id
      where i.slug in ('pasteque', 'noix-coco-rapee', 'spaetzle', 'aneth', 'biere') and s.kind <> 'none') <> 5 then
    raise exception 'Sources de prix : ingrédients introuvables.';
  end if;
end;
$$;
