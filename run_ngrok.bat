@echo off
REM ============================================
REM Start ngrok HTTPS Tunnel
REM ============================================

echo.
echo ========================================
echo Starting ngrok Tunnel for HTTPS
echo ========================================
echo.

REM Check if pyngrok is installed
python -c "import pyngrok" >nul 2>&1
if errorlevel 1 (
    echo ❌ pyngrok not installed!
    echo Installing now...
    pip install pyngrok
)

REM Check if ngrok auth token is configured
python -c "from pyngrok import ngrok; ngrok.get_authtoken()" >nul 2>&1
if errorlevel 1 (
    echo.
    echo ❌ ngrok auth token not configured!
    echo.
    echo Please run:
    echo   ngrok config add-authtoken YOUR_TOKEN_HERE
    echo.
    echo Get your token at: https://ngrok.com/
    echo.
    pause
    exit /b 1
)

echo ✅ Starting tunnel...
echo.

cd /d "%~dp0"
python start_ngrok.py

pause
