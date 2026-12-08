@echo off
chcp 65001 >nul
title Genshin Build Tracker - Summary
cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
) else if exist "venv\Scripts\activate.bat" (
    call "venv\Scripts\activate.bat"
)

echo ==========================================
echo   GENSHIN BUILD TRACKER - SUMMARY
echo ==========================================
echo.

python main.py

echo.
pause