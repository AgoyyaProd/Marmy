-- 0108 — Retrait du réglage « Ordre des rayons de mon magasin » (aucun foyer ne l'utilisait) :
-- la liste de courses suit toujours l'ordre par défaut des rayons. Colonne vide partout.
-- (public.text_array_is_distinct reste : 0033, semaine type, l'utilise.)

do $$
begin
  if exists (select 1 from public.households where aisle_order is not null) then
    raise exception 'Un foyer a un ordre des rayons : retrait annulé.';
  end if;
end;
$$;

revoke update (aisle_order) on public.households from authenticated;
alter table public.households drop column aisle_order;
