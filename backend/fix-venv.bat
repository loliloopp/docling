@echo off
REM Quick fix script for venv and dependencies

setlocal enabledelayedexpansion

echo.
echo ==========================================
echo   Backend Setup - Quick Fix
echo ==========================================
echo.

REM Check if we're in the backend directory
if not exist requirements.txt (
    echo Error: requirements.txt not found. Make sure you're in the backend directory.
    pause
    exit /b 1
)

REM Deactivate venv if active (won't error if not active)
echo [1/3] Cleaning up old virtual environment...
if exist venv (
    rmdir /s /q venv
    if errorlevel 1 (
        echo Error removing venv. It might be in use. Close all terminals and try again.
        pause
        exit /b 1
    )
)

REM Create fresh venv
echo [2/3] Creating new virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error creating venv. Make sure Python 3.10+ is installed.
    pause
    exit /b 1
)

REM Activate and upgrade pip
echo [3/3] Installing dependencies (this may take 2-5 minutes)...
call venv\Scripts\activate.bat
python -m pip install --upgrade pip -q

echo.
echo Installing packages - this may take a while...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo Error installing dependencies. See above for details.
    echo.
    echo Possible solutions:
    echo 1. Make sure you have Python 3.10 or higher installed
    echo 2. Close all other terminals using this venv
    echo 3. Check your internet connection
    pause
    exit /b 1
)

echo.
echo ==========================================
echo   ✅ Setup Complete!
echo ==========================================
echo.
echo Virtual environment is now ready.
echo Run the following to start backend:
echo.
echo   venv\Scripts\activate
echo   python -m app.main
echo.
echo ==========================================
echo.

pause

