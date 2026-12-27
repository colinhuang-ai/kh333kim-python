@echo off
REM Called by Windows Task Scheduler at 07:00 every day.
cd /d "%~dp0"
if not exist logs mkdir logs
if exist .venv\Scripts\python.exe (
    .venv\Scripts\python.exe main.py >> logs\scheduler.log 2>&1
) else (
    python main.py >> logs\scheduler.log 2>&1
)
