"""Recettes du catalogue trop proches : compare deux à deux les ingrédients obligatoires
(variantes ramenées à leur famille, sel, poivre, eau et matières grasses ignorés) et les titres.

Entrée : export TSV (slug, titre, nouveau t/f, tags, ingrédients séparés par des virgules),
obtenu avec (dans psql, -At -F tabulation) :
  select r.slug, r.title, false, array_to_string(r.tags, ','),
    string_agg(coalesce(p.slug, i.slug), ',' order by coalesce(p.slug, i.slug))
      filter (where not ri.is_optional and coalesce(p.slug, i.slug) not in
              ('sel', 'poivre', 'eau', 'huile-olive', 'huile-tournesol', 'beurre'))
  from public.recipes r
  join public.recipe_ingredients ri on ri.recipe_id = r.id
  join public.ingredients i on i.id = ri.ingredient_id
  left join public.ingredients p on p.id = i.parent_id
  where r.status = 'published' and r.household_id is null
  group by r.id;
Usage : python3 scripts/recettes-doublons.py recettes.tsv
"""
import csv, sys, unicodedata, re, itertools
from difflib import SequenceMatcher
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8')]
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9 ]',' ',t)
STOP=set('de du des la le les et au aux a l d en un une sur avec sans minute express facon maison petits petites'.split())
recs=[]
for slug,title,new,tags,ings in rows:
    words=set(w for w in norm(title).split() if w not in STOP and len(w)>2)
    recs.append(dict(slug=slug,title=title,new=new=='t',tags=set(tags.split(',')),ings=set(ings.split(',')) if ings else set(),words=words))
out=[]
for a,b in itertools.combinations(recs,2):
    if not a['ings'] or not b['ings']: continue
    jac=len(a['ings']&b['ings'])/len(a['ings']|b['ings'])
    tsim=SequenceMatcher(None,norm(a['title']),norm(b['title'])).ratio()
    wov=len(a['words']&b['words'])/max(1,min(len(a['words']),len(b['words'])))
    score=max(jac, 0.6*jac+0.4*tsim)
    if jac>=0.75 or (jac>=0.55 and (tsim>=0.6 or wov>=0.75)) or tsim>=0.85:
        out.append((round(score,2),round(jac,2),round(tsim,2),a,b))
out.sort(key=lambda x:-x[0])
for s,j,t,a,b in out:
    flag='NOUVEAU ' if a['new'] or b['new'] else ''
    print(f"{flag}{s} | ingr {j} titre {t} | {a['title']}  <->  {b['title']}")
print(len(out),'paires', file=sys.stderr)
