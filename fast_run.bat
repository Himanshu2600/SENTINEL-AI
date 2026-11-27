@echo off
echo Killing old processes...
taskkill /F /IM python.exe /T >nul 2>&1
timeout /t 2 /nobreak >nul

echo Starting Dashboard...
python -m streamlit run src/dashboard.py
pause
