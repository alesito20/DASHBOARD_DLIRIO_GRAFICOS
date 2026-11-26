@echo off
cd /d "%~dp0"
python -m pip install -r requirements.txt
if errorlevel 1 (
  echo Error al instalar las librerias. Verifica Python e internet.
  pause
  exit /b 1
)
python -m streamlit run app.py
pause
