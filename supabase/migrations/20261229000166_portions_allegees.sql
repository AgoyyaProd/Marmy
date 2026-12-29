-- Allège les portions de 60 plats au-delà de 850 kcal ou 58 g de protéines par part :
-- seules les quantités changent (viande, féculent, fromage). Généré par
-- scripts/generate-portions-0166.py.

create temporary table _portions (recipe text, ingredient text, old_q numeric, new_q numeric, unit text) on commit drop;
insert into _portions values
  ('galbi-jjim-plat-cotes-boeuf', 'riz-rond', 300, 250, 'g'),
  ('plat-de-cotes-barbecue-four-pommes-de-terre', 'boeuf-plat-cotes', 1200, 1000, 'g'),
  ('mafe-poulet', 'riz', 280, 250, 'g'),
  ('bandeja-paisa-haricots-riz', 'riz', 250, 220, 'g'),
  ('lapin-moutarde-tagliatelles', 'tagliatelles', 350, 280, 'g'),
  ('couscous-royal-agneau-poulet-merguez', 'semoule', 400, 360, 'g'),
  ('travers-porc-miel-soja-riz', 'porc-travers', 1200, 1000, 'g'),
  ('travers-porc-miel-soja-riz', 'riz-thai', 300, 250, 'g'),
  ('feijoada-haricots-noirs-porc', 'riz', 250, 220, 'g'),
  ('feuillete-brie-poireaux', 'brie', 200, 150, 'g'),
  ('saucisses-oignons-confits-puree-patate-douce', 'saucisse', 8, 6, 'piece'),
  ('massaman-boeuf-pommes-de-terre-cacahuetes', 'boeuf-paleron', 700, 600, 'g'),
  ('massaman-boeuf-pommes-de-terre-cacahuetes', 'riz-jasmin', 300, 250, 'g'),
  ('silpancho-bolivien-riz-pommes-de-terre', 'riz', 300, 250, 'g'),
  ('poulet-nanban-sauce-tartare-riz', 'riz-rond', 300, 250, 'g'),
  ('poulet-hainanais-riz-gingembre', 'riz-jasmin', 350, 280, 'g'),
  ('ojja-merguez-oeufs-harissa', 'merguez', 8, 6, 'piece'),
  ('ojja-merguez-oeufs-harissa', 'pain', 400, 300, 'g'),
  ('poulet-pane-parmesan-creme-basilic-spaetzle', 'spaetzle', 500, 400, 'g'),
  ('nasi-lemak-poulet-sambal', 'riz-jasmin', 300, 250, 'g'),
  ('pabellon-criollo-boeuf-haricots-noirs', 'boeuf-paleron', 700, 600, 'g'),
  ('pabellon-criollo-boeuf-haricots-noirs', 'riz', 300, 250, 'g'),
  ('sancocho-panameen-poulet-manioc', 'riz', 200, 160, 'g'),
  ('baleadas-honduras-haricots-oeufs', 'farine', 300, 250, 'g'),
  ('nyama-choma-ugali-kachumbari', 'farine-mais', 300, 250, 'g'),
  ('lechon-mojo-moros-y-cristianos', 'porc-epaule', 1000, 800, 'g'),
  ('lechon-mojo-moros-y-cristianos', 'riz', 300, 250, 'g'),
  ('mtewem-boulettes-ail-pois-chiches', 'pain', 400, 300, 'g'),
  ('saucisses-four-pommes-de-terre-oignons-rouges', 'saucisse', 8, 6, 'piece'),
  ('griot-porc-bananes-pesees-pikliz', 'porc-epaule', 1000, 800, 'g'),
  ('chivito-uruguayen-frites', 'boeuf-rumsteck', 500, 400, 'g'),
  ('buta-kakuni-poitrine-braisee', 'porc-poitrine', 800, 600, 'g'),
  ('buta-kakuni-poitrine-braisee', 'riz-rond', 300, 250, 'g'),
  ('oyakodon', 'riz-rond', 300, 260, 'g'),
  ('agneau-aubergines-tomate-cumin-semoule', 'semoule', 300, 250, 'g'),
  ('korokke-croquettes-pomme-de-terre-boeuf', 'riz-rond', 250, 200, 'g'),
  ('yassa-poulet', 'riz', 280, 250, 'g'),
  ('tempura-crevettes-legumes-riz', 'riz-rond', 300, 250, 'g'),
  ('gnocchis-fourme-ambert-poire-noix', 'gnocchi', 500, 400, 'g'),
  ('ramen-shoyu-poulet-oeuf-marine', 'nouilles-oeufs', 400, 320, 'g'),
  ('poulet-citron-olives', 'semoule', 300, 250, 'g'),
  ('ragout-boeuf-nigerian-tomate-riz', 'boeuf-paleron', 700, 600, 'g'),
  ('ragout-boeuf-nigerian-tomate-riz', 'riz', 300, 250, 'g'),
  ('sancocho-dominicain-viandes-tubercules', 'riz', 160, 120, 'g'),
  ('poulet-frit-coreen-soja-ail', 'poulet-haut-cuisse', 900, 800, 'g'),
  ('poulet-frit-coreen-soja-ail', 'riz-rond', 300, 250, 'g'),
  ('poulet-jerk-riz-haricots-coco', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('poulet-jerk-riz-haricots-coco', 'riz', 300, 250, 'g'),
  ('raclette-au-four-pommes-de-terre-jambon-cru', 'raclette', 300, 250, 'g'),
  ('raclette-au-four-pommes-de-terre-jambon-cru', 'jambon-cru', 100, 80, 'g'),
  ('joue-boeuf-vin-rouge-carottes-puree', 'boeuf-joue', 1000, 800, 'g'),
  ('joue-boeuf-vin-rouge-carottes-puree', 'pomme-de-terre', 1000, 800, 'g'),
  ('merguez-semoule-legumes', 'semoule', 300, 250, 'g'),
  ('truffade-cantal-lardons', 'cantal', 200, 160, 'g'),
  ('truffade-cantal-lardons', 'lardon', 100, 80, 'g'),
  ('truffade-cantal-lardons', 'pomme-de-terre', 700, 600, 'g'),
  ('tofu-curry-rouge-epinards-coco', 'tofu', 400, 300, 'g'),
  ('mchuzi-wa-kuku-curry-poulet-tanzanien', 'poulet-haut-cuisse', 900, 800, 'g'),
  ('mchuzi-wa-kuku-curry-poulet-tanzanien', 'riz', 300, 250, 'g'),
  ('colombo-porc-legumes-riz', 'porc-epaule', 900, 750, 'g'),
  ('colombo-porc-legumes-riz', 'riz', 300, 250, 'g'),
  ('milanesa-napolitana-puree', 'boeuf-rumsteck', 600, 500, 'g'),
  ('milanesa-napolitana-puree', 'mozzarella', 150, 120, 'g'),
  ('boeuf-braise-biere-carottes-farfalle', 'boeuf-bourguignon', 800, 700, 'g'),
  ('la-bandera-poulet-riz-haricots', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('la-bandera-poulet-riz-haricots', 'riz', 300, 250, 'g'),
  ('chtitha-djej-poulet-sauce-rouge', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('chtitha-djej-poulet-sauce-rouge', 'semoule', 300, 250, 'g'),
  ('fricassee-poulet-creole-riz-haricots', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('fricassee-poulet-creole-riz-haricots', 'riz', 300, 250, 'g'),
  ('sudado-pollo-colombien-riz', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('sudado-pollo-colombien-riz', 'riz', 300, 250, 'g'),
  ('osso-buco-tomate-gremolata-riz', 'riz', 300, 250, 'g'),
  ('pollo-chilindron-poivrons-jambon', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('pollo-chilindron-poivrons-jambon', 'riz', 300, 250, 'g'),
  ('curry-birman-poulet-tomate', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('curry-birman-poulet-tomate', 'riz-jasmin', 300, 250, 'g'),
  ('pepian-poulet-guatemala', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('pepian-poulet-guatemala', 'riz', 300, 250, 'g'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'poulet-haut-cuisse', 1000, 800, 'g'),
  ('dak-bokkeumtang-poulet-pomme-de-terre', 'riz-rond', 300, 250, 'g'),
  ('adobo-poulet-vinaigre-soja', 'poulet-haut-cuisse', 1000, 900, 'g'),
  ('paleron-fondant-oignons-thym', 'boeuf-paleron', 1000, 800, 'g'),
  ('pot-au-feu', 'boeuf-bourguignon', 1.5, 1.2, 'kg');

update public.recipe_ingredients ri
set quantity = p.new_q,
    quantity_base = p.new_q * case p.unit when 'kg' then 1000 when 'cl' then 10 else 1 end
from _portions p, public.recipes r, public.ingredients i
where r.slug = p.recipe and r.household_id is null and i.slug = p.ingredient
  and ri.recipe_id = r.id and ri.ingredient_id = i.id
  and ri.quantity = p.old_q and ri.unit_code = p.unit;

do $$
begin
  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id
      join public.ingredients i on i.id = ri.ingredient_id join _portions p
      on p.recipe = r.slug and p.ingredient = i.slug and r.household_id is null
      where ri.quantity = p.new_q) <> (select count(*) from _portions) then
    raise exception 'Quantité inattendue : migration annulée.';
  end if;
end $$;
