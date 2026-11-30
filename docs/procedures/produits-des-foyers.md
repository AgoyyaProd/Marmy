# Produits créés par les foyers → catalogue commun

Procédure suivie chaque semaine par la tâche programmée « Marmy — produits des foyers »,
ou à la demande. **Rien n'est appliqué en production sans l'accord explicite d'Agoyya.**

## 1. Relever les demandes (lecture seule, projet Supabase `uqsttwxyeqqxvcxrhsrn`)

```sql
select i.name, f.name as famille, i.category, i.default_dimension,
       count(distinct i.household_id) as foyers, min(i.created_at)::date as depuis
from public.ingredients i
left join public.ingredients f on f.id = i.parent_id
where i.household_id is not null and i.merged_into is null
group by 1, 2, 3, 4 order by foyers desc, depuis;
```

Regrouper les graphies proches (casse, accents, pluriel). Ne jamais relever ni citer les
foyers, leurs membres ou le contenu de leur garde-manger : seulement le nom du produit, sa
famille, son rayon et le nombre de foyers.

## 2. Préparer chaque ajout

Pour chaque produit retenu (un produit plausible, alimentaire, pas une marque ; sinon le
signaler sans l'ajouter) :

- **Doublon ?** Chercher d'abord dans le catalogue (nom et synonymes, `ingredient_aliases`) :
  si le produit existe sous un autre nom, proposer seulement d'ajouter le synonyme et de
  promouvoir vers ce produit existant.
- **Slug** en kebab-case, **nom** français, **catégorie** (`src/lib/categories.ts`),
  **dimension** (masse, volume, pièce), **famille** (`parent_id`) si c'en est une sorte.
- **Nutrition** : `python3 scripts/ciqual-search.py "<motif>"` (table Ciqual 2025 versionnée).
  Code Ciqual honnête seulement ; sinon pas de nutrition (et ajouter le slug à la liste des
  exceptions de `tests/db/nutrition.test.ts`, avec la raison). Ne jamais inventer de valeur.
- **Poids unitaire** (dimension pièce) ou **densité** (volume) : seulement avec une source
  citée dans la migration ; sinon préférer la masse.
- **Allergènes et régimes** selon les conventions existantes (voir les migrations récentes
  0095 à 0102) ; en cas de doute sur un produit industriel, signaler l'allergène courant
  (« à vérifier sur l'étiquette »).
- **Prix** : `ingredient_price_sources` en `none` (aucune source vérifiée).
- **Synonymes** : le nom, les graphies des foyers, les pluriels courants ; vérifier qu'aucun
  n'est déjà pris (`ingredient_aliases` est unique).

## 3. Écrire la migration

Un seul fichier `supabase/migrations/<horodatage>_catalogue_produits_foyers.sql`, sur le modèle
de 0095–0102, qui pour chaque produit : insère l'ingrédient commun (et ses synonymes,
allergènes, régimes, nutrition, source de prix), puis appelle

```sql
select public.promote_household_ingredients(
  (select id from public.ingredients where slug = '<slug commun>'),
  array(select id from public.ingredients
        where household_id is not null and merged_into is null
          and public.normalize_alias(name) in (public.normalize_alias('<graphie 1>'), …))
);
```

et se termine par un bloc `do $$ … $$` qui vérifie le résultat. Ajouter un test dans
`tests/db/variantes-stock.test.ts` (nouveau produit présent, nutrition, allergènes, alias).

## 4. Vérifier, proposer, attendre l'accord

1. Tests : `npm run -s format:check`, `npm run -s lint`, `./node_modules/.bin/tsc --noEmit -p .`,
   `npx vitest run --project unit`, puis les tests de base de données (voir le README).
2. Pousser sur une branche `catalogue/produits-<date>` et ouvrir une pull request
   (`gh pr create`) qui liste chaque produit : nom, famille ou rayon, code Ciqual (ou
   « aucun, raison »), allergènes, nombre de foyers. **Ne pas** appliquer la migration en
   production, **ne pas** fusionner.
3. Résumer en français, en quelques lignes, ce qui est proposé et le lien de la pull request.
   Agoyya valide ensuite dans une session : la migration est alors appliquée en production
   (`apply_migration`) puis la pull request fusionnée.

S'il n'y a aucune nouvelle demande, le dire en une ligne et s'arrêter.
