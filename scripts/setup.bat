@echo off
cd /d "%~dp0.."
title J.A.R.V.I.S. TITAN Setup
echo Checking Python...
python --version
if errorlevel 1 (
  echo Python was not found. Install Python and enable "Add Python to PATH".
  pause
  exit /b 1
)
echo.
echo No third-party packages are required.
if not exist data mkdir data
echo Setup complete. Double-click scripts\start.bat.
pause
