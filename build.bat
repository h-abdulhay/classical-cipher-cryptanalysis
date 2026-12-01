@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   Kriptotahlil - EXE yasash
echo ============================================

where python >nul 2>nul
if errorlevel 1 (
    echo [XATO] Python topilmadi. python.org dan o'rnating va "Add Python to PATH" ni belgilang.
    pause
    exit /b 1
)

echo [1/4] Toza virtual muhit yaratilmoqda...
if exist venv rmdir /s /q venv
python -m venv venv
call venv\Scripts\activate

echo [2/4] Kutubxonalar o'rnatilmoqda...
python -m pip install --upgrade pip
pip install customtkinter pyinstaller

echo [3/4] EXE yasalmoqda (bir necha daqiqa ketishi mumkin)...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
pyinstaller --onefile --windowed --name Kriptotahlil ^
    --collect-all customtkinter ^
    --add-data "utils\quadgrams.txt;utils" ^
    main.py

if not exist dist\Kriptotahlil.exe (
    echo [XATO] EXE yasalmadi. Yuqoridagi xabarlarni o'qing.
    pause
    exit /b 1
)

echo [4/4] Tayyor!
echo.
echo   EXE fayl: %cd%\dist\Kriptotahlil.exe
echo.
echo Setup.exe (o'rnatuvchi) yasash uchun Inno Setup da installer.iss ni oching va Compile bosing.
pause
