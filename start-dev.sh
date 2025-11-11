#!/bin/bash
# Docling Document Processor - Development Startup Script (macOS/Linux)
# This script starts both backend and frontend servers in the same terminal

echo ""
echo "=========================================="
echo "   Docling Document Processor"
echo "   Development Environment"
echo "=========================================="
echo ""

# Create logs directory if it doesn't exist
mkdir -p logs

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "=========================================="
    echo "   Shutting down servers..."
    echo "=========================================="
    echo ""
    # Kill all background jobs
    jobs -p | xargs -r kill 2>/dev/null
    exit 0
}

# Set trap for Ctrl+C
trap cleanup SIGINT

# Start Backend
echo "[1/2] Starting Backend Server (Port 8000)..."
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment and start backend
source venv/bin/activate
pip install -q -r requirements.txt > /dev/null 2>&1

# Start backend in background
python -m app.main > ../logs/backend.log 2>&1 &
BACKEND_PID=$!

# Wait a bit for backend to start
sleep 3

# Go back to root
cd ..

# Start Frontend
echo "[2/2] Starting Frontend Server (Port 5200)..."
cd frontend

# Install dependencies if needed
if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies (this may take a minute)..."
    npm install --legacy-peer-deps
fi

echo ""
echo "=========================================="
echo "   ✅ Servers Started Successfully!"
echo "=========================================="
echo ""
echo "   Backend:  http://localhost:8000"
echo "   Frontend: http://localhost:5200"
echo "   Docs:     http://localhost:8000/docs"
echo ""
echo "   Press Ctrl+C to stop servers"
echo "=========================================="
echo ""

# Start frontend (this will run in foreground and display logs)
npm run dev

# Cleanup function will be called on Ctrl+C
