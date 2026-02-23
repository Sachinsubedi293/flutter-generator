@echo off
:: ─────────────────────────────────────────────────────────────────────────────
:: Flutter Clean Architecture Generator — Local Windows Build Script
:: Produces:  dist\FlutterCleanArchGenerator.exe
:: ─────────────────────────────────────────────────────────────────────────────

echo [BUILD] Flutter Clean Architecture Generator
echo.

:: ---------- check Python ----------
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python not found. Install Python 3.8+ and add it to PATH.
    pause & exit /b 1
)

:: ---------- install / upgrade deps ----------
echo [1/3] Installing dependencies...
pip install -r requirements-build.txt --quiet
if %errorlevel% neq 0 (
    echo [ERROR] pip install failed.
    pause & exit /b 1
)

:: ---------- clean previous build ----------
echo [2/3] Cleaning previous build...
if exist dist\FlutterCleanArchGenerator.exe del /f /q dist\FlutterCleanArchGenerator.exe
if exist build rmdir /s /q build

:: ---------- build ----------
echo [3/3] Building executable...
pyinstaller flutter_clean_arch_generator.spec --noconfirm
if %errorlevel% neq 0 (
    echo [ERROR] PyInstaller failed. See output above.
    pause & exit /b 1
)

echo.
echo [OK] Build complete!
echo      Output: dist\FlutterCleanArchGenerator.exe
echo.
pause
