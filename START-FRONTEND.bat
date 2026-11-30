@echo off
setlocal
cd /d "%~dp0frontend"
if not exist "node_modules" (
  echo Frontend dependencies are missing. Run SETUP-WINDOWS.bat first.
  pause
  exit /b 1
)
echo Starting WebTask AI frontend...
call npm run dev
pause
