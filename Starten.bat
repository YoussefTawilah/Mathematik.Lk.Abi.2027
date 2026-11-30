@echo off
setlocal
set "MATHEABI_LOCAL_TRACKER=1"
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto install
where py >nul 2>nul
if errorlevel 1 goto usepython
py -3 -m venv ".venv"
if not errorlevel 1 goto install
:usepython
python -m venv ".venv"
if errorlevel 1 goto failed
:install
if exist ".venv\phase1-ready" goto run
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo OK>".venv\phase1-ready"
:run
if /I "%~1"=="test" goto tests
".venv\Scripts\python.exe" -m streamlit run app.py --server.address localhost --browser.gatherUsageStats false
if errorlevel 1 goto failed
exit /b 0
:tests
".venv\Scripts\python.exe" -m pytest -q
exit /b %errorlevel%
:failed
echo Start fehlgeschlagen. Bitte Python-Installation und Internetverbindung pruefen.
pause
exit /b 1
