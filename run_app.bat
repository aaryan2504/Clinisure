@echo off
title CliniSure - Explainable Medical Report Simplification System
echo ==============================================================
echo     CliniSure: Explainable Medical Report Simplifier
echo     AI in Healthcare - Bennett University
echo ==============================================================
echo.
echo Launching CliniSure Dashboard...
echo.

where py >nul 2>nul
if %ERRORLEVEL% equ 0 (
    py -3.12 -m streamlit run app.py
) else (
    "C:\Users\aarya\AppData\Local\Programs\Python\Python312\python.exe" -m streamlit run app.py
)

if %ERRORLEVEL% neq 0 (
    "C:\Users\aarya\AppData\Local\Programs\Python\Python312\python.exe" -m streamlit run app.py
)

pause
