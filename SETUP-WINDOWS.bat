@echo off
setlocal
cd /d "%~dp0"
title WebTask AI - First-time setup

echo ==========================================
echo       WebTask AI - First-time setup
echo ==========================================
echo.

where py >nul 2>nul
if errorlevel 1 (
  echo ERROR: Python launcher was not found.
  echo Install Python 3.11 or newer from https://www.python.org/downloads/
  pause
  exit /b 1
)

where node >nul 2>nul
if errorlevel 1 (
  echo ERROR: Node.js was not found.
  echo Install Node.js LTS from https://nodejs.org/
  pause
  exit /b 1
)

where npm >nul 2>nul
if errorlevel 1 (
  echo ERROR: npm was not found. Reinstall Node.js LTS.
  pause
  exit /b 1
)

where ollama >nul 2>nul
if errorlevel 1 (
  echo ERROR: Ollama was not found.
  echo Install Ollama from https://ollama.com/download
  pause
  exit /b 1
)

echo [1/5] Creating Python virtual environment...
if not exist "backend\.venv\Scripts\python.exe" (
  py -3 -m venv "backend\.venv"
  if errorlevel 1 goto failed
)

echo [2/5] Installing backend packages...
"backend\.venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto failed
"backend\.venv\Scripts\python.exe" -m pip install -r "backend\requirements.txt"
if errorlevel 1 goto failed

echo [3/5] Installing Playwright Chromium...
"backend\.venv\Scripts\python.exe" -m playwright install chromium
if errorlevel 1 goto failed

echo [4/5] Installing frontend packages...
cd /d "%~dp0frontend"
call npm install
if errorlevel 1 goto failed
cd /d "%~dp0"

echo [5/5] Checking Ollama model...
ollama pull qwen3.5:2b
if errorlevel 1 goto failed

echo.
echo SETUP COMPLETE!
echo Next: double-click START-WEBTASK.bat
pause
exit /b 0

:failed
echo.
echo SETUP FAILED. Read the error above, fix the missing dependency, and run SETUP-WINDOWS.bat again.
pause
exit /b 1
