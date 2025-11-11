.PHONY: help install install-backend install-frontend dev backend frontend clean lint test

help:
	@echo "Docling Document Processor - Development Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make install              Install both backend and frontend dependencies"
	@echo "  make install-backend      Install backend dependencies"
	@echo "  make install-frontend     Install frontend dependencies"
	@echo ""
	@echo "Development:"
	@echo "  make dev                  Run both backend and frontend"
	@echo "  make backend              Run only backend server"
	@echo "  make frontend             Run only frontend server"
	@echo ""
	@echo "Maintenance:"
	@echo "  make clean                Remove all generated files"
	@echo "  make lint                 Lint frontend code"
	@echo ""

install: install-backend install-frontend
	@echo "✅ Installation complete!"

install-backend:
	@echo "Installing backend dependencies..."
	cd backend && python -m venv venv
	cd backend && venv/Scripts/pip install -r requirements.txt || venv/bin/pip install -r requirements.txt

install-frontend:
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

dev:
	@echo "Starting development environment..."
	@echo "Backend will run on http://localhost:8000"
	@echo "Frontend will run on http://localhost:5173"
	@if exist start-dev.bat (start-dev.bat) else (bash start-dev.sh)

backend:
	@echo "Starting backend server..."
	cd backend && venv/Scripts/python -m app.main || venv/bin/python -m app.main

frontend:
	@echo "Starting frontend server..."
	cd frontend && npm run dev

clean:
	@echo "Cleaning up..."
	rm -rf backend/venv backend/__pycache__ backend/**/__pycache__
	rm -rf backend/uploads backend/results backend/logs
	rm -rf frontend/node_modules frontend/dist
	@echo "✅ Cleanup complete!"

lint:
	@echo "Linting frontend code..."
	cd frontend && npm run lint

format:
	@echo "Formatting frontend code..."
	cd frontend && npm run format 2>/dev/null || echo "No format script defined"

test:
	@echo "Running tests..."
	@echo "⚠️  Tests not yet implemented"

docker-build:
	@echo "Building Docker image..."
	docker build -t docling-processor:latest .

docker-run:
	@echo "Running Docker container..."
	docker run -p 8000:8000 -v $$(pwd)/uploads:/app/uploads -v $$(pwd)/results:/app/results docling-processor:latest

.DEFAULT_GOAL := help

