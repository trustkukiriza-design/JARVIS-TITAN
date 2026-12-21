@echo off
cd /d "%~dp0.."
title J.A.R.V.I.S. TITAN
python main.py
if errorlevel 1 (
  echo.
  echo Could not start with the "python" command.
  echo Try: py -3 main.py
  pause
)
