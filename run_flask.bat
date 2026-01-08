@echo off
REM Start Stock Report Dashboard - Flask App
REM Script để chạy Flask app trên Windows

echo.
echo ===============================================
echo   STOCK REPORT DASHBOARD - FLASK APPLICATION
echo ===============================================
echo.

cd /d "%~dp0"

echo Checking Python environment...
call .venv\Scripts\activate.bat

if errorlevel 1 (
    echo Error: Cannot activate virtual environment
    pause
    exit /b 1
)

echo ✓ Python environment activated
echo.
echo Starting Flask Application...
echo ================================================
echo 📱 Web Dashboard: http://localhost:5000
echo 📊 Management: http://localhost:5000/groups
echo ================================================
echo.

python app.py

pause
