# -*- coding: utf-8 -*-
"""
Completează un șablon Excel branded (Sabloane/template.xlsx) cu date,
păstrând logo, culori și anteturi. Scrie doar în celule.

Rulare:  python scripturi\genereaza_excel.py
"""
from pathlib import Path
from openpyxl import load_workbook

PROIECT = Path(__file__).resolve().parent.parent
SABLON  = PROIECT / "Sabloane" / "template.xlsx"
IESIRE  = PROIECT / "Rezultate" / "raport_generat.xlsx"

wb = load_workbook(str(SABLON))   # păstrează tot designul șablonului
ws = wb.active

# Scrie în celule (adaptează adresele la șablonul tău)
ws["B2"] = "Grant European 2026"
ws["B3"] = "Numele clientului"
ws["B4"] = "150.000 EUR"

# Exemplu de formulă (Excel o calculează la deschidere):
# ws["B10"] = "=SUM(B5:B9)"

IESIRE.parent.mkdir(exist_ok=True)
wb.save(str(IESIRE))
print(f"Gata! Fișierul a fost salvat în: {IESIRE}")
