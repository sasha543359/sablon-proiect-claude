# -*- coding: utf-8 -*-
"""
Convertește un document Word în PDF, identic cu ce arată în Word
(fonturi, logo, diacritice — toate fidele).

CONDIȚII:
- Microsoft Word trebuie să fie instalat pe calculator.
- Închide documentul în Word înainte de a rula scriptul (altfel dă eroare).

Rulare:  python scripturi\converteste_pdf.py
"""
from pathlib import Path
from docx2pdf import convert

PROIECT = Path(__file__).resolve().parent.parent
INTRARE = PROIECT / "Rezultate" / "document_generat.docx"
IESIRE  = PROIECT / "Rezultate" / "document_generat.pdf"

convert(str(INTRARE), str(IESIRE))
print(f"Gata! PDF-ul a fost salvat în: {IESIRE}")
