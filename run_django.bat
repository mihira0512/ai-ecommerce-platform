@echo off
REM ============================================
REM AI Ecommerce - Django + ngrok Launcher
REM ============================================

echo.
echo ========================================
echo Starting AI Ecommerce Platform
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found! Please install Python.
    pause
    exit /b 1
)

REM Check if pyngrok is installed
python -c "import pyngrok" >nul 2>&1
if errorlevel 1 (
    echo Installing pyngrok...
    pip install pyngrok
)

REM Display instructions
echo.
echo ========================================
echo SETUP INSTRUCTIONS
echo ========================================
echo.
echo 1️⃣  You need an ngrok auth token:
echo    - Go to https://ngrok.com/
echo    - Sign up (free)
echo    - Copy your auth token from dashboard
echo.
echo 2️⃣  Add your token (run once):
echo    ngrok config add-authtoken YOUR_TOKEN_HERE
echo.
echo 3️⃣  You'll need TWO terminal windows:
echo    - Terminal 1: Django Server (this one)
echo    - Terminal 2: ngrok Tunnel
echo.
echo Starting Django server on http://127.0.0.1:8000/
echo.
pause

REM Start Django server
cd /d "%~dp0"
python manage.py runserver

pause
