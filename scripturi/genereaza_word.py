# -*- coding: utf-8 -*-
"""
Generează un document Word din șablonul firmei (Sabloane/template.docx).
Șablonul conține deja logo, fonturi, culori, antet și subsol.
În șablon, locurile variabile sunt scrise cu {{ nume_camp }} (sintaxă Jinja2).

Rulare:  python scripturi\genereaza_word.py
"""
from pathlib import Path
from docxtpl import DocxTemplate

# Căi calculate relativ la folderul proiectului (robust, indiferent de unde rulezi)
PROIECT = Path(__file__).resolve().parent.parent
SABLON  = PROIECT / "Sabloane" / "template.docx"
IESIRE  = PROIECT / "Rezultate" / "document_generat.docx"

# Datele care se completează în șablon (cheile = numele din {{ }})
date = {
    "titlu_proiect": "Grant European 2026",
    "client":        "Numele clientului",
    "suma":          "150.000 EUR",
    "data":          "08.06.2026",
}

doc = DocxTemplate(str(SABLON))
doc.render(date)
IESIRE.parent.mkdir(exist_ok=True)
doc.save(str(IESIRE))
print(f"Gata! Documentul a fost salvat în: {IESIRE}")
