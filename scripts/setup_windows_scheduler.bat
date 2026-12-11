@echo off
REM ─────────────────────────────────────────────────────────────────────────────
REM  MyAIAgent — Daily Agent Scheduler Setup
REM  Schedules daily_agent.py to run every weekday at 09:15 (local time).
REM
REM  Run this ONCE as Administrator to register the task.
REM  The task writes trading_output.txt and daily_report.json to the project folder.
REM
REM  To remove:  schtasks /delete /tn "MyAIAgent-DailyAgent" /f
REM  To run now: schtasks /run /tn "MyAIAgent-DailyAgent"
REM ─────────────────────────────────────────────────────────────────────────────

set PYTHON=C:\Users\biges\AppData\Local\Python\pythoncore-3.14-64\python.exe
set SCRIPT=C:\Users\biges\MyAIAgent\daily_agent.py
set TASK_NAME=MyAIAgent-DailyAgent

echo Registering scheduled task: %TASK_NAME%
echo Python: %PYTHON%
echo Script: %SCRIPT%
echo Schedule: Weekdays at 09:15
echo.

schtasks /create /tn "%TASK_NAME%" ^
  /tr "\"%PYTHON%\" \"%SCRIPT%\"" ^
  /sc WEEKLY /d MON,TUE,WED,THU,FRI ^
  /st 09:15 ^
  /f

if %errorlevel% equ 0 (
    echo.
    echo SUCCESS — task registered.
    echo Run manually anytime with:
    echo   schtasks /run /tn "%TASK_NAME%"
) else (
    echo.
    echo FAILED — try running this script as Administrator.
)

pause
