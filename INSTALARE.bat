@echo off
chcp 65001 >nul
title Instalare biblioteci Python pentru documente
setlocal

echo ============================================================
echo   Instalare biblioteci Python pentru lucrul cu documente
echo   Word, Excel, PDF, PowerPoint, grafice
echo ============================================================
echo.

REM --- 1) Verifica daca Python este instalat ---
python --version >nul 2>&1
if errorlevel 1 (
    echo [EROARE] Python nu este instalat sau nu este in PATH.
    echo.
    echo Pasi:
    echo   1. Se va deschide pagina de descarcare Python.
    echo   2. Descarca si instaleaza Python.
    echo   3. IMPORTANT: la instalare BIFEAZA "Add Python to PATH".
    echo   4. Dupa instalare, ruleaza din nou acest fisier ^(INSTALARE.bat^).
    echo.
    start "" https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo Python gasit:
python --version
echo.

REM --- 2) Actualizeaza pip ---
echo Actualizez pip...
python -m pip install --upgrade pip
echo.

REM --- 3) Instaleaza bibliotecile (cele deja prezente sunt sarite automat) ---
echo Instalez bibliotecile necesare...
echo ^(cele deja instalate sunt sarite automat^)
echo.
python -m pip install python-docx docxtpl openpyxl pillow docx2pdf python-pptx matplotlib pdfplumber
set RC=%errorlevel%
echo.

if not "%RC%"=="0" (
    echo ============================================================
    echo   [ATENTIE] A aparut o eroare la instalare.
    echo   Verifica mesajele de mai sus si ruleaza din nou.
    echo ============================================================
    echo.
    pause
    exit /b 1
)

echo ============================================================
echo   GATA! Toate bibliotecile sunt instalate.
echo ============================================================
echo.
echo Nota: pentru a transforma documente Word in PDF este nevoie
echo de Microsoft Word instalat pe acest calculator.
echo.
echo Poti inchide aceasta fereastra.
echo.
pause
