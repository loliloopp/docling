"""
Конфигурация приложения.
Загружает переменные окружения из .env файла.
"""

import os
from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Настройки приложения."""

    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 8000))
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"

    # CORS
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:5200",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5200",
        "http://127.0.0.1:8000",
        "http://192.168.8.118:3000",
        "http://192.168.8.118:5173",
        "http://192.168.8.118:5200",
        "http://192.168.8.118:8000",
    ]

    # Файловые системы
    BASE_DIR: Path = Path(__file__).parent.parent.parent
    UPLOADS_DIR: Path = BASE_DIR / "uploads"
    RESULTS_DIR: Path = BASE_DIR / "results"
    LOGS_DIR: Path = BASE_DIR / "logs"

    # Ограничения файлов
    MAX_FILE_SIZE: int = 100 * 1024 * 1024  # 100 MB
    ALLOWED_EXTENSIONS: set[str] = {
        "pdf",
        "docx",
        "xlsx",
        "pptx",
        "png",
        "jpg",
        "jpeg",
        "tiff",
        "tif",
    }

    # Очистка
    FILE_RETENTION_HOURS: int = 48  # Удалять файлы старше 48 часов

    # VLM/LLM API
    VLM_API_URL: str = os.getenv("VLM_API_URL", "http://localhost:8001")
    VLM_TIMEOUT: int = 60  # Таймаут для VLM запросов

    # Docling
    ENABLE_OCR: bool = os.getenv("ENABLE_OCR", "True").lower() == "true"
    DOCLING_LAYOUT_MODEL: str = os.getenv("DOCLING_LAYOUT_MODEL", "heron")

    class Config:
        """Pydantic config."""

        env_file = ".env"
        case_sensitive = True

    def __init__(self, **kwargs):
        """Инициализация настроек с созданием необходимых папок."""
        super().__init__(**kwargs)
        # Создаем необходимые папки
        self.UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
        self.RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        self.LOGS_DIR.mkdir(parents=True, exist_ok=True)


settings = Settings()

