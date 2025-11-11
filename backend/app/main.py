"""
FastAPI приложение для обработки документов через Docling.
Основные функции:
- PDF → XLSX (табличные части)
- Все форматы → Markdown для RAG
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routes import documents
from app.utils.logger import setup_logging

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager для FastAPI приложения."""
    logger.info("🚀 Starting Docling Document Processing Server")
    logger.info(f"Upload folder: {settings.UPLOADS_DIR}")
    logger.info(f"Results folder: {settings.RESULTS_DIR}")
    yield
    logger.info("🛑 Shutting down server")


# Создаем FastAPI приложение
app = FastAPI(
    title="Docling Document Processor",
    description="API для обработки документов (PDF→XLSX, все форматы→MD для RAG)",
    version="1.0.0",
    lifespan=lifespan,
)

# Настройка CORS для React фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Включаем routes
app.include_router(documents.router, prefix="/api", tags=["documents"])


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok", "message": "Docling Document Processor is running"}


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "Docling Document Processor",
        "version": "1.0.0",
        "docs": "/docs",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level="info",
    )

