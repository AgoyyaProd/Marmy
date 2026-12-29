"""Migration 0166 : allège les portions des plats au-delà de 850 kcal ou 58 g de protéines par part.

Seules les quantités changent (ingrédients, étapes et titres intacts). Données :
scripts/data/portions-allegees-0166.txt, une ligne « recette ingrédient nouvelle-quantité »
dans l'unité déjà utilisée par la recette. Les flammekueches restent des plats plaisir.
Chaque mise à jour vérifie l'ancienne quantité : un écart fait échouer la migration.
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts/data/portions-allegees-0166.txt"
OUT = ROOT / "supabase/migrations/20261229000166_portions_allegees.sql"
DB = sys.argv[1] if len(sys.argv) > 1 else "postgresql://postgres:postgres@127.0.0.1:5432/meal_test"
FACTOR = {"g": 1, "kg": 1000, "ml": 1, "cl": 10, "piece": 1}

rows = [l.split() for l in DATA.read_text().splitlines() if l.strip()]
lines = [
    "-- Allège les portions de 60 plats au-delà de 850 kcal ou 58 g de protéines par part :",
    "-- seules les quantités changent (viande, féculent, fromage). Généré par",
    "-- scripts/generate-portions-0166.py.",
    "",
    "create temporary table _portions (recipe text, ingredient text, old_q numeric, new_q numeric, unit text) on commit drop;",
    "insert into _portions values",
]
vals = []
for recipe, ing, new in rows:
    out = subprocess.check_output(["psql", "-At", "-F", "|", DB, "-c",
        f"select ri.quantity, ri.unit_code from recipes r join recipe_ingredients ri on ri.recipe_id = r.id "
        f"join ingredients i on i.id = ri.ingredient_id where r.slug = '{recipe}' and i.slug = '{ing}' and r.household_id is null"]).decode().split()
    if len(out) != 1:
        sys.exit(f"{recipe} / {ing} : {len(out)} lignes")
    old, unit = out[0].split("|")
    if float(new) >= float(old):
        sys.exit(f"{recipe} / {ing} : {new} n'est pas une baisse de {old}")
    vals.append(f"  ('{recipe}', '{ing}', {float(old):g}, {float(new):g}, '{unit}')")
lines.append(",\n".join(vals) + ";")
lines += [
    "",
    "update public.recipe_ingredients ri",
    "set quantity = p.new_q,",
    "    quantity_base = p.new_q * case p.unit when 'kg' then 1000 when 'cl' then 10 else 1 end",
    "from _portions p, public.recipes r, public.ingredients i",
    "where r.slug = p.recipe and r.household_id is null and i.slug = p.ingredient",
    "  and ri.recipe_id = r.id and ri.ingredient_id = i.id",
    "  and ri.quantity = p.old_q and ri.unit_code = p.unit;",
    "",
    "do $$",
    "begin",
    "  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id",
    "      join public.ingredients i on i.id = ri.ingredient_id join _portions p",
    "      on p.recipe = r.slug and p.ingredient = i.slug and r.household_id is null",
    "      where ri.quantity = p.new_q) <> (select count(*) from _portions) then",
    "    raise exception 'Quantité inattendue : migration annulée.';",
    "  end if;",
    "end $$;",
    "",
]
OUT.write_text("\n".join(lines))
print(OUT, len(vals), "quantités")
