"""Corrections de recettes déjà publiées : remettre la recette d'origine quand un ingrédient
avait été remplacé faute d'être au référentiel.

Chaque correction a son fichier de données (scripts/data/recipes-fixN.py, appels à
recipe(...) comme pour un lot, avec old_slug= quand le slug change) et un petit script
scripts/generate-recipes-fixN.py qui appelle run_fix(...). La migration ajoute les ingrédients
manquants, réécrit la recette en place (même identifiant : plannings, notes et historique
restent attachés), puis remplace ses ingrédients et ses étapes.
Le fichier généré n'est jamais édité une fois appliqué.
"""
import re
import sys
from pathlib import Path

from recipes_lot import ROOT, build_rows, existing_slugs, known_ingredients, lot1, new_ingredient_sql


def read_fix(n):
    rows = []

    def recipe(slug, title, description, servings, prep, cook, tags, ingredients, steps, storage,
               rest=0, old_slug=None):
        rows.append(dict(slug=slug, title=title, description=description, servings=servings,
                         prep=prep, cook=cook, tags=tags, ingredients=ingredients, steps=steps,
                         storage=storage, rest=rest, old_slug=old_slug or slug))

    exec((ROOT / f"scripts/data/recipes-fix{n}.py").read_text(encoding="utf-8"), {"recipe": recipe})
    return rows


def last_lot():
    return max(int(m.group(1)) for p in (ROOT / "scripts/data").glob("recipes-lot*.py")
               if (m := re.fullmatch(r"recipes-lot(\d+)\.py", p.name)))


def run_fix(n, migration, summary, new_ingredients=None):
    NEW = new_ingredients or {}
    R = read_fix(n)
    q = lot1.q
    # Les slugs du fichier lui-même y figurent déjà (existing_slugs lit les corrections) : on
    # retire les nouveaux, sinon chaque renommage passerait pour un doublon.
    published = existing_slugs(last_lot() + 1) - ({r["slug"] for r in R} - {r["old_slug"] for r in R})
    for r in R:
        if r["old_slug"] not in published:
            raise SystemExit(f"recette à corriger introuvable : {r['old_slug']}")
        if r["slug"] != r["old_slug"] and r["slug"] in published:
            raise SystemExit(f"nouveau slug déjà pris : {r['slug']}")
    # build_rows refuse un slug déjà vu : on lui passe un ensemble vide, les doublons du
    # fichier lui-même restent détectés.
    recipe_rows, ing_rows, step_rows = build_rows(R, known_ingredients(NEW), set())
    generator = Path(sys.argv[0]).name
    slugs = ", ".join(q(r["slug"]) for r in R)
    fix_rows = [f"  ({q(r['old_slug'])}, " + row.strip()[1:-1] + f", {r['rest']})"
                for r, row in zip(R, recipe_rows)]
    out = [
        f"-- {migration} — Recettes remises dans leur version d'origine : {summary}.",
        f"-- Fichier GÉNÉRÉ par scripts/{generator} depuis scripts/data/recipes-fix{n}.py.",
        "-- Les ingrédients qui manquaient au référentiel sont ajoutés ; chaque recette est réécrite",
        "-- en place (même identifiant), puis ses ingrédients et ses étapes sont remplacés.",
        "-- Le matériel est recalculé par les déclencheurs. Ne jamais éditer une fois appliqué.",
        f"-- {len(R)} recettes, {len(ing_rows)} lignes d'ingrédients, {len(step_rows)} étapes"
        + (f", {len(NEW)} nouveaux ingrédients." if NEW else "."),
        "",
        *(new_ingredient_sql(q, NEW) + [""] if NEW else []),
        "update public.recipes r set slug = v.slug, title = v.title, description = v.description,",
        "  storage_note = v.storage, servings = v.servings, prep_minutes = v.prep, cook_minutes = v.cook,",
        "  rest_minutes = v.rest, tags = v.tags",
        "from (values",
        ",\n".join(fix_rows),
        ") as v(old_slug, slug, title, description, storage, servings, prep, cook, tags, rest)",
        "where r.slug = v.old_slug and r.household_id is null;",
        "",
        "do $$",
        "begin",
        f"  if (select count(*) from public.recipes where slug in ({slugs}) and household_id is null) <> {len(R)} then",
        "    raise exception 'Recette à corriger introuvable.';",
        "  end if;",
        "end;",
        "$$;",
        "",
        "delete from public.recipe_ingredients ri using public.recipes r",
        f"where r.id = ri.recipe_id and r.household_id is null and r.slug in ({slugs});",
        "",
        "delete from public.recipe_steps st using public.recipes r",
        f"where r.id = st.recipe_id and r.household_id is null and r.slug in ({slugs});",
        "",
        "insert into public.recipe_ingredients (recipe_id, ingredient_id, quantity, unit_code, is_optional,",
        "  preparation_note, position)",
        "select r.id, i.id, v.qty, v.unit, v.optional, v.note, v.pos",
        "from (values",
        ",\n".join(ing_rows),
        ") as v(recipe, ingredient, qty, unit, optional, note, pos)",
        "join public.recipes r on r.slug = v.recipe and r.household_id is null",
        "join public.ingredients i on i.slug = v.ingredient;",
        "",
        "insert into public.recipe_steps (recipe_id, position, instruction)",
        "select r.id, v.pos, v.instruction",
        "from (values",
        ",\n".join(step_rows),
        ") as v(recipe, pos, instruction)",
        "join public.recipes r on r.slug = v.recipe and r.household_id is null;",
        "",
        "-- Garde-fou : une jointure silencieusement vide (slug introuvable) fait échouer la migration.",
        "do $$",
        "begin",
        "  if (select count(*) from public.recipe_ingredients ri join public.recipes r on r.id = ri.recipe_id",
        f"      where r.household_id is null and r.slug in ({slugs})) <> {len(ing_rows)}",
        "    or (select count(*) from public.recipe_steps st join public.recipes r on r.id = st.recipe_id",
        f"      where r.household_id is null and r.slug in ({slugs})) <> {len(step_rows)} then",
        "    raise exception 'Lignes manquantes dans la correction de recettes.';",
        "  end if;",
        "end;",
        "$$;",
        "",
    ]
    sys.stdout.write("\n".join(out))
    print(f"{len(R)} recettes, {len(ing_rows)} ingrédients, {len(step_rows)} étapes, {len(NEW)} nouveaux ingrédients",
          file=sys.stderr)
