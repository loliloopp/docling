@echo off
REM Docling Document Processor - Development Startup Script (Windows)
REM This script starts both backend and frontend servers in the same terminal

setlocal enabledelayedexpansion

echo.
echo ==========================================
echo   Docling Document Processor
echo   Development Environment
echo ==========================================
echo.

REM Create logs directory if it doesn't exist
if not exist logs mkdir logs

REM =====================
REM SETUP BACKEND
REM =====================
echo [1/2] Setting up Backend Server (Port 8000)...
cd backend

REM Check if venv exists, if not create it
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error creating venv. Make sure Python is installed and accessible.
        pause
        exit /b 1
    )
)

REM Activate venv and install requirements
echo Installing/checking backend dependencies...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt
if errorlevel 1 (
    echo Error installing requirements. Trying again...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Failed to install requirements.
        pause
        exit /b 1
    )
)

REM Start backend using the venv python
echo Starting Backend...
start /B "" venv\Scripts\python.exe -m app.main

REM Wait for backend to start
timeout /t 3 /nobreak

REM Go back to root
cd ..

REM =====================
REM SETUP FRONTEND
REM =====================
echo.
echo [2/2] Setting up Frontend Server (Port 5200)...
cd frontend

REM Install npm dependencies if node_modules doesn't exist
if not exist node_modules (
    echo Installing npm dependencies (this may take a minute)...
    call npm install --legacy-peer-deps
    if errorlevel 1 (
        echo Error installing npm dependencies.
        pause
        exit /b 1
    )
)

REM Start frontend
echo.
echo ==========================================
echo   ✅ Servers Started Successfully!
echo ==========================================
echo.
echo   Backend:  http://localhost:8000
echo   Frontend: http://localhost:5200
echo   Docs:     http://localhost:8000/docs
echo.
echo   Close this window or press Ctrl+C to stop servers
echo ==========================================
echo.

call npm run dev

endlocal
pause
