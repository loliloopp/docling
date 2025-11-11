"""Управление файлами (загрузка, сохранение, удаление)."""

import asyncio
import logging
import shutil
import uuid
from datetime import datetime, timedelta
from pathlib import Path

from app.config import settings

logger = logging.getLogger(__name__)


class FileManager:
    """Менеджер для управления файлами."""

    @staticmethod
    def generate_job_id() -> str:
        """Генерирует уникальный job_id."""
        return str(uuid.uuid4())

    @staticmethod
    def get_upload_path(job_id: str) -> Path:
        """Получает папку загрузки для конкретной задачи."""
        path = settings.UPLOADS_DIR / job_id
        path.mkdir(parents=True, exist_ok=True)
        return path

    @staticmethod
    def get_results_path(job_id: str) -> Path:
        """Получает папку результатов для конкретной задачи."""
        path = settings.RESULTS_DIR / job_id
        path.mkdir(parents=True, exist_ok=True)
        return path

    @staticmethod
    def get_file_path(job_id: str, filename: str, is_upload: bool = True) -> Path:
        """Получает полный путь к файлу."""
        base_path = FileManager.get_upload_path(job_id) if is_upload else FileManager.get_results_path(job_id)
        return base_path / filename

    @staticmethod
    async def save_uploaded_file(job_id: str, file_content: bytes, filename: str) -> Path:
        """Сохраняет загруженный файл."""
        try:
            upload_path = FileManager.get_upload_path(job_id)
            file_path = upload_path / filename

            # Сохраняем файл асинхронно
            def write_file():
                with open(file_path, "wb") as f:
                    f.write(file_content)

            await asyncio.to_thread(write_file)
            logger.info(f"✅ File saved: {file_path} (size: {len(file_content) / 1024:.2f}KB)")
            return file_path
        except Exception as e:
            logger.error(f"❌ Error saving file: {e}")
            raise

    @staticmethod
    async def save_result_file(job_id: str, content: bytes | str, filename: str) -> Path:
        """Сохраняет файл результата."""
        try:
            results_path = FileManager.get_results_path(job_id)
            file_path = results_path / filename

            def write_file():
                mode = "wb" if isinstance(content, bytes) else "w"
                with open(file_path, mode) as f:
                    f.write(content)

            await asyncio.to_thread(write_file)
            logger.info(f"✅ Result saved: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"❌ Error saving result: {e}")
            raise

    @staticmethod
    def get_file_size(file_path: Path) -> int:
        """Получает размер файла в байтах."""
        if file_path.exists():
            return file_path.stat().st_size
        return 0

    @staticmethod
    def validate_file_extension(filename: str) -> bool:
        """Проверяет расширение файла."""
        ext = filename.split(".")[-1].lower()
        return ext in settings.ALLOWED_EXTENSIONS

    @staticmethod
    def delete_job_files(job_id: str) -> bool:
        """Удаляет все файлы задачи (upload и results)."""
        try:
            upload_path = settings.UPLOADS_DIR / job_id
            results_path = settings.RESULTS_DIR / job_id

            if upload_path.exists():
                shutil.rmtree(upload_path)
                logger.info(f"🗑️ Deleted upload folder: {upload_path}")

            if results_path.exists():
                shutil.rmtree(results_path)
                logger.info(f"🗑️ Deleted results folder: {results_path}")

            return True
        except Exception as e:
            logger.error(f"❌ Error deleting job files: {e}")
            return False

    @staticmethod
    async def cleanup_old_files() -> None:
        """Асинхронно удаляет старые файлы (старше FILE_RETENTION_HOURS)."""
        try:
            cutoff_time = datetime.now() - timedelta(hours=settings.FILE_RETENTION_HOURS)

            for directory in [settings.UPLOADS_DIR, settings.RESULTS_DIR]:
                if not directory.exists():
                    continue

                for job_folder in directory.iterdir():
                    if job_folder.is_dir():
                        mod_time = datetime.fromtimestamp(job_folder.stat().st_mtime)
                        if mod_time < cutoff_time:
                            await asyncio.to_thread(shutil.rmtree, job_folder)
                            logger.info(f"🗑️ Cleaned up old folder: {job_folder}")
        except Exception as e:
            logger.error(f"❌ Error during cleanup: {e}")

