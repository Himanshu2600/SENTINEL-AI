@echo off
echo Starting Fraud Detection Dashboard...
cd /d "%~dp0"
call python -m streamlit run src/dashboard.py
pause
