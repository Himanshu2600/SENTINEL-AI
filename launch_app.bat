@echo off
echo Cleaning up old processes...
taskkill /F /IM python.exe /T >nul 2>&1
timeout /t 2 /nobreak >nul

echo Launching Fraud Detection Project...
cd /d "%~dp0"
python start_project.py
pause
