@echo off
cd /d "%~dp0"
if exist venv\Scripts\python.exe (
  venv\Scripts\python.exe sample_run.py
) else (
  python sample_run.py
)
echo.
echo Take your terminal screenshot now. This is fictional demo data.
pause
