# Șablon de proiect pentru lucrul cu Claude Code pe documente

Un kit gata făcut pentru a lucra cu **Claude Code** la documente de firmă (Word, Excel, PDF):
project management, granturi, oferte, automatizări. Tu arunci fișierele în folder,
Claude face singur ordinea, învață stilul firmei și ține minte de la o sesiune la alta.

---

## Instalare (o singură dată pe calculator)

1. **Python** — descarcă de la https://python.org și bifează **„Add Python to PATH"** la instalare.
   *(Singurul lucru obligatoriu pentru biblioteci. Restul vine mai jos.)*
2. **Bibliotecile pentru documente** — **dublu-clic pe `INSTALARE.bat`** din folder.
   Le instalează singur și sare automat peste cele deja prezente.
   *(Variantă manuală în PowerShell: `python -m pip install -r scripturi/requirements.txt`)*
3. **Git** — descarcă de la https://git-scm.com (Next, Next, Finish). *(Sau folosește „Download ZIP".)*
4. **Claude Code** — instalează-l conform instrucțiunilor Anthropic (`claude`).
5. **Microsoft Word** — necesar doar pentru conversia Word → PDF.

### Ce instalează `INSTALARE.bat`
`python-docx` (Word), `docxtpl` (șabloane Word), `openpyxl` (Excel), `pillow` (imagini),
`docx2pdf` (Word→PDF), `python-pptx` (PowerPoint), `matplotlib` (grafice), `pdfplumber` (citit PDF-uri).

---

## Pentru fiecare proiect nou

1. **Clonează** acest șablon într-un folder nou pe Desktop, cu numele proiectului:
   ```
   git clone <URL-UL-REPO> "Grant-Mediu-2026"
   ```
   *(sau, mai simplu, pe GitHub apasă „Code ▸ Download ZIP" și dezarhivează pe Desktop.)*
2. **Aruncă în folder** (direct în rădăcină) TOATE fișierele proiectului: documentele
   firmei, șabloane, logo-uri, imagini, oferte, tabele — în dezordine, nu contează.
3. Deschide Claude Code în folder (clic dreapta în folder → „Deschide în Terminal" → scrie `claude`).
4. Urmează fluxul de mai jos.

---

## Fluxul de lucru (3 prompturi)

| Când | Ce faci |
|------|---------|
| **Prima dată** pe proiect | Lipești `Prompturi/1_PROMPT_INITIALIZARE.txt`. Claude sortează fișierele, învață designul firmei și își face memoria. |
| **În timpul lucrului** | Ceri normal: „fă-mi oferta în Word după șablonul firmei, cu datele astea…". Claude îți spune mereu calea unde a salvat. |
| **Înainte să închizi** | Lipești `Prompturi/2_PROMPT_SALVARE.txt`. Claude salvează tot pe disc. |
| **Data următoare** | Lipești `Prompturi/3_PROMPT_CONTINUARE.txt`. Claude reîncarcă memoria și continuă. |

---

## Ce conține folderul

- `Prompturi/` — cele 3 prompturi gata de copiat
- `Sabloane/` — șabloanele firmei (template.docx, template.xlsx, logo.png) — vezi `Sabloane/CITESTE-MA.txt`
- `Documente/` — fișierele de lucru primite (Claude le citește, nu le strică)
- `Rezultate/` — aici apar documentele generate
- `scripturi/` — scripturi gata făcute pentru Word / Excel / PDF
- `CLAUDE.md` — memoria proiectului (se încarcă **automat** la pornire)
- `STATUS.md` — ce s-a făcut și ce urmează (importat automat prin linia `@STATUS.md` din CLAUDE.md)

---

## Cum funcționează memoria (de ce merge)

- `CLAUDE.md` din rădăcina folderului se încarcă **automat** la fiecare pornire — e „creierul" proiectului.
- `STATUS.md` se încarcă pentru că `CLAUDE.md` îl importă cu linia `@STATUS.md`.
- Claude **nu ține minte conversația** de la o zi la alta — supraviețuiește doar ce e scris pe disc.
  De aceea rulezi promptul de **SALVARE** înainte de a închide și pe cel de **CONTINUARE** când redeschizi.

## Cele 3 reguli de aur

1. **Un proiect = un folder = un singur `CLAUDE.md`** în rădăcina lui.
2. **Brandingul stă în șablon, nu în cod.** Schimbi designul o dată în `template.docx` și gata.
3. Rulează mereu **SALVARE** la final și **CONTINUARE** la început.

---

## Diacritice (important pentru granturi)

Folosește ș și ț cu **virgulă dedesubt** (ș = U+0219, ț = U+021B), nu cu sedilă (ş, ţ) — arată
aproape la fel, dar variantele cu sedilă strică căutarea/sortarea pe portalurile EU. Folosește
fonturi care le au corect: Calibri, Cambria, Arial, Segoe UI.
