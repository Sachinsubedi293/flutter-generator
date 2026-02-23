@echo off
REM Flutter Clean Architecture Generator Launcher
REM Windows Batch Script

echo ================================================
echo Flutter Clean Architecture Generator
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from python.org
    pause
    exit /b 1
)

echo Starting generator...
echo.

REM Change to generator directory
cd /d "%~dp0"

REM Run the generator
python flutter_clean_arch_generator.py

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start generator
    pause
)
