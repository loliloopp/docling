@echo off
REM Simple startup script - recommended way to run the project

setlocal enabledelayedexpansion

echo.
echo ==========================================
echo   Docling Document Processor
echo   Starting servers...
echo ==========================================
echo.

REM Store current directory
set ROOT_DIR=%cd%

REM =====================
REM SETUP AND START BACKEND
REM =====================
echo [1/2] Starting Backend (http://localhost:8000)...
cd "%ROOT_DIR%\backend"

REM Create venv if it doesn't exist
if not exist venv (
    echo Creating Python virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install requirements
echo Installing Python packages...
pip install -q -r requirements.txt >nul 2>&1

REM Start backend in background
echo Backend starting...
start "Backend" cmd /k "cd /d "%ROOT_DIR%\backend" && call venv\Scripts\activate.bat && python -m app.main"

REM Wait for backend to initialize
timeout /t 4 /nobreak

REM =====================
REM SETUP AND START FRONTEND
REM =====================
echo.
echo [2/2] Starting Frontend (http://localhost:5200)...
cd "%ROOT_DIR%\frontend"

REM Install npm dependencies if needed
if not exist node_modules (
    echo Installing Node.js packages (first time - this takes a minute)...
    call npm install --legacy-peer-deps
)

REM Show info
echo.
echo ==========================================
echo   ✅ Applications Started!
echo ==========================================
echo.
echo   Frontend:     http://localhost:5200
echo   Backend:      http://localhost:8000
echo   API Docs:     http://localhost:8000/docs
echo.
echo ==========================================
echo.

REM Start frontend
call npm run dev

endlocal

