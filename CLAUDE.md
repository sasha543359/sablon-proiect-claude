# Memoria proiectului — [NUMELE PROIECTULUI]

@STATUS.md

> Acest fișier este „memoria" pe care Claude o citește automat la fiecare pornire.
> Linia `@STATUS.md` de mai sus face ca și fișierul STATUS.md să se încarce automat.
> Se completează prin promptul de INIȚIALIZARE. Ține-l sub ~200 de rânduri.

## 1. Rezumatul proiectului
(Se completează la inițializare — 5 rânduri: despre ce e proiectul, clientul, scopul, termenul-limită.)

## 2. Reguli de design ale firmei (branding documente)
- Font text: (ex: Calibri 11)
- Font titluri: (ex: Calibri 16, bold)
- Culori brand (HEX): (ex: #0F4C81, #F2A900)
- Logo: (fișier și poziție — ex: Sabloane\logo.png, sus-stânga în antet)
- Antet / subsol: (ce conțin)
- Margini: (ex: 2.5 cm)
- Structura standard a documentelor: (secțiuni obligatorii, ordinea lor)

## 3. Convenții de foldere și denumire fișiere
- `Documente\`  — fișiere primite / de lucru (doar citire)
- `Sabloane\`   — șabloanele firmei (template.docx, template.xlsx, logo.png)
- `Rezultate\`  — documentele generate de Claude
- Denumire fișiere: (ex: AAAA-LL-ZZ_Client_TipDocument.docx)

## 4. Glosar (termeni interni, abrevieri)
- (ex: GAL = Grup de Acțiune Locală; CF = cerere de finanțare)

## 5. Cum se produc documentele
- Word:  șablon `Sabloane\template.docx` → script `scripturi\genereaza_word.py`
- Excel: șablon `Sabloane\template.xlsx` → script `scripturi\genereaza_excel.py`
- PDF:   din Word, cu `scripturi\converteste_pdf.py` (necesită Microsoft Word)

## Reguli permanente pentru Claude
- Scrie diacriticele românești CORECTE: ș și ț cu virgulă dedesubt (nu cu sedilă).
- NU modifica și NU șterge documentele din `Documente\`. Generează doar în `Rezultate\`.
- Respectă întocmai regulile de design de mai sus la fiecare document.
- Când un fișier nou e aruncat în rădăcina folderului, înțelege ce este și mută-l în
  folderul potrivit (Sabloane / Documente), fără să-l strici, apoi spune-mi unde l-ai pus.
- De fiecare dată când creezi sau modifici un document, spune-mi CALEA COMPLETĂ unde l-ai salvat.
- Păstrează acest fișier concis; detaliile și istoricul merg în STATUS.md.
