@echo off
REM ============================================
REM AI Ecommerce - Quick Start Guide
REM ============================================

cls
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║      🎉 AI Ecommerce Platform - Get Started 🎉        ║
echo ╚════════════════════════════════════════════════════════╝
echo.
echo Everything is installed! Just 3 steps to get HTTPS working:
echo.
echo 📋 WHAT YOU NEED TO DO:
echo.
echo   1️⃣  Get ngrok token from https://ngrok.com/
echo       (Sign up → copy auth token)
echo.
echo   2️⃣  Configure ngrok in PowerShell:
echo       ngrok config add-authtoken YOUR_TOKEN_HERE
echo.
echo   3️⃣  Run these two commands in separate terminals:
echo.
echo       Terminal 1: python manage.py runserver
echo       Terminal 2: python start_ngrok.py
echo.
echo.
echo ✨ THEN YOU'LL GET:
echo.
echo   📱 Camera Scanner: https://YOUR_NGROK_URL/camera/scan/
echo   🔍 AI Search: https://YOUR_NGROK_URL/
echo   💬 Voice Assistant: Click 🎤 button on home page
echo   📊 Analytics: https://YOUR_NGROK_URL/analytics/
echo.
echo.
echo 📚 FULL DOCUMENTATION:
echo    - Open: GET_STARTED.md (this guide)
echo    - Details: NGROK_QUICK_START.md
echo    - Issues: TROUBLESHOOTING.md
echo.
echo ════════════════════════════════════════════════════════
echo.
pause
