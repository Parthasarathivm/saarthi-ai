@echo off
setlocal
cd /d "%~dp0"
if not exist "backend\.venv\Scripts\python.exe" (
  echo First run SETUP-WINDOWS.bat.
  pause
  exit /b 1
)
if not exist "frontend\node_modules" (
  echo First run SETUP-WINDOWS.bat.
  pause
  exit /b 1
)
echo Opening backend and frontend terminals...
start "WebTask AI Backend" powershell -NoExit -ExecutionPolicy Bypass -Command "Set-Location -LiteralPath '%~dp0backend'; .\.venv\Scripts\python.exe -m uvicorn main:app"
start "WebTask AI Frontend" powershell -NoExit -ExecutionPolicy Bypass -Command "Set-Location -LiteralPath '%~dp0frontend'; npm run dev"
echo.
echo Wait for Vite to display its Local URL, then open http://localhost:5173
echo Backend docs: http://127.0.0.1:8000/docs
