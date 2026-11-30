"""Recherche dans la table Ciqual 2025 versionnée (scripts/data/ciqual-2025.csv).

Source : Anses, Table de composition nutritionnelle des aliments Ciqual 2025 (licence ouverte
Etalab), fichier Table_Ciqual_2025_FR_2025_11_03.xls. Valeurs pour 100 g, lues comme
scripts/generate-nutrition-migration.py : « traces » et « < seuil » = 0, « - » = vide.

Usage : python3 scripts/ciqual-search.py "tortellini" "pâtes.*farcies"
         (expressions régulières, insensibles à la casse ; ou un code : 25181)
"""
import csv
import re
import sys
from pathlib import Path

TABLE = Path(__file__).resolve().parent / "data" / "ciqual-2025.csv"


def main(patterns: list[str]) -> None:
    rows = list(csv.DictReader(TABLE.open(encoding="utf-8")))
    for pattern in patterns:
        print(f"== {pattern}")
        if pattern.isdigit():
            hits = [r for r in rows if r["code"] == pattern]
        else:
            rx = re.compile(pattern, re.IGNORECASE)
            hits = [r for r in rows if rx.search(r["nom"])]
        for r in hits[:40]:
            values = ", ".join(r[k] or "null" for k in list(r)[2:])
            print(f"{r['code']} | {r['nom']} | {values}")


if __name__ == "__main__":
    main(sys.argv[1:])
