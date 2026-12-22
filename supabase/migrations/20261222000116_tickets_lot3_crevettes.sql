-- Relevés de tickets de caisse : scripts/data/receipts/2026-12-22.txt
-- Généré par scripts/generate-receipts-migration.py ; 19 lignes reprises,
-- 1 lignes hors prix (raisons dans le fichier source).
-- Complète 0115 : crevettes en poids décortiqué (précisé par l'utilisateur) ; les 18 lignes déjà chargées sont ignorées (on conflict).

insert into public.receipt_prices
  (ingredient_id, store_label, purchased_on, receipt_label, pack_quantity, pack_unit, cents)
select i.id, v.store, v.purchased_on::date, v.label, v.qty::numeric, v.unit, v.cents
from (values
  ('pousse-soja', 'E.Leclerc', '2026-12-07', 'GERMES SOJA,3X90G,NOTRE JARDIN', 270, 'g', 203),
  ('sardine-boite', 'E.Leclerc', '2026-12-07', 'SARDINE TOURNESO.P/OCEAN.3X135', 405, 'g', 369),
  ('haricot-vert', 'E.Leclerc', '2026-12-07', 'HARIC.VERT EX/FIN.N/JARD.3X110G', 330, 'g', 223),
  ('sauce-soja', 'E.Leclerc', '2026-12-07', 'SAUCE SOJA 125ML TDM.12.5CL', 125, 'ml', 83),
  ('nuoc-mam', 'E.Leclerc', '2026-12-07', 'SAUCE NUOC MAM TDM..125ML', 125, 'ml', 97),
  ('beurre', 'E.Leclerc', '2026-12-07', 'BEURRE 1/2 SEL PAYSAN BRETON', 250, 'g', 313),
  ('boeuf-steak', 'E.Leclerc', '2026-12-07', 'STEAK* CAISSETTE A GRILLER', 700, 'g', 565),
  ('poulet-filet', 'E.Leclerc', '2026-12-07', 'FILETS DE POULET BLANC,720G', 720, 'g', 947),
  ('muffin-anglais', 'E.Leclerc', '2026-12-14', 'MUFFINS BLANCS X4,E/D''OR,250G', 4, 'piece', 149),
  ('tortilla', 'E.Leclerc', '2026-12-14', 'TORTILLAS DE BLE, 320G', 320, 'g', 169),
  ('lait-coco', 'E.Leclerc', '2026-12-14', 'LAIT DE COCO,200ML', 200, 'ml', 88),
  ('pain', 'E.Leclerc', '2026-12-14', 'BAG. TRADIROUGE 3+1 OFR,1KG', 1, 'kg', 285),
  ('avocat', 'E.Leclerc', '2026-12-14', 'AVOCATS LOT X2', 2, 'piece', 218),
  ('ail', 'E.Leclerc', '2026-12-14', 'AIL BLANC 3 TETES', 30, 'piece', 299),
  ('butternut', 'E.Leclerc', '2026-12-14', 'COURGE BUTTERNUT', 1.2, 'kg', 199),
  ('fromage-frais', 'E.Leclerc', '2026-12-14', 'FROMAGE NATURE MME LOIK180G', 180, 'g', 192),
  ('saumon-fume', 'E.Leclerc', '2026-12-14', 'SAUMON FUME ATLANT 200G ECO', 200, 'g', 452),
  ('poulet-filet', 'E.Leclerc', '2026-12-14', 'FILETS DE POULET BLANC,720G', 720, 'g', 947),
  ('crevette', 'E.Leclerc', '2026-12-14', 'CREVETTE ROSE 30/50', 330, 'g', 631)
) as v(slug, store, purchased_on, label, qty, unit, cents)
join public.ingredients i on i.slug = v.slug
on conflict (store_label, purchased_on, receipt_label) do nothing;
