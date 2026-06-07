@echo off
echo ========================================
echo  PlantGuard AI - Backend Server
echo ========================================
echo.

REM Check Python version
python --version
echo.

REM Check if requirements are installed
echo Checking dependencies...
python -c "import fastapi" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Start the server
echo.
echo Starting API server...
echo API Docs: http://localhost:8000/docs
echo.
python main.py

pause
