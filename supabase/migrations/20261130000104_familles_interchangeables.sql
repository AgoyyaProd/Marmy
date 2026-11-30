-- 0104 — Familles interchangeables : pour une famille ainsi marquée, toutes les variantes se
-- remplacent entre elles. Une recette qui demande des spaghetti accepte des penne en stock
-- (menu, liste de courses, décompte en cuisinant) ; une recette qui demande du riz basmati
-- accepte du riz thaï. Seulement les pâtes sèches et le riz long : le riz rond (risotto) est
-- une autre famille, les pâtes à lasagne et les pâtes fraîches n'en font pas partie.

alter table public.ingredients
  add column variants_interchangeable boolean not null default false;

update public.ingredients set variants_interchangeable = true where slug in ('pates', 'riz');

grant select (variants_interchangeable) on public.ingredients to anon;
