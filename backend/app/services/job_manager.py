"""Менеджер для управления задачами обработки документов."""

import asyncio
import logging
from datetime import datetime
from typing import Optional

from app.services.docling_service import DoclingService
from app.services.export_service import ExportService
from app.utils.constants import ProcessingStatus
from app.utils.file_manager import FileManager

logger = logging.getLogger(__name__)

# In-memory хранилище статусов (для простоты, без БД)
_jobs_storage: dict[str, dict] = {}
_jobs_lock = asyncio.Lock()


class JobManager:
    """Менеджер для управления задачами обработки."""

    @staticmethod
    async def create_job(
        job_id: str,
        file_path: str,
        file_name: str,
        file_format: str,
        enable_vlm: bool = False,
        output_format: str = "xlsx",
    ) -> None:
        """Создает новую задачу."""
        async with _jobs_lock:
            _jobs_storage[job_id] = {
                "job_id": job_id,
                "status": ProcessingStatus.PENDING,
                "progress": 0,
                "file_name": file_name,
                "file_format": file_format,
                "file_path": file_path,
                "enable_vlm": enable_vlm,
                "output_format": output_format,
                "uploaded_at": datetime.utcnow(),
                "started_at": None,
                "completed_at": None,
                "result_file": None,
                "export_format": None,
                "error": None,
            }
            logger.info(f"[{job_id}] 📝 Job created")

    @staticmethod
    async def get_job_status(job_id: str) -> Optional[dict]:
        """Получает статус задачи."""
        async with _jobs_lock:
            return _jobs_storage.get(job_id)

    @staticmethod
    async def update_job_status(
        job_id: str,
        status: str,
        progress: int = None,
        error: str = None,
    ) -> None:
        """Обновляет статус задачи."""
        async with _jobs_lock:
            if job_id in _jobs_storage:
                job = _jobs_storage[job_id]
                job["status"] = status
                
                if progress is not None:
                    job["progress"] = progress
                
                if status == ProcessingStatus.PROCESSING and job["started_at"] is None:
                    job["started_at"] = datetime.utcnow()
                
                if status == ProcessingStatus.COMPLETED:
                    job["completed_at"] = datetime.utcnow()
                    job["progress"] = 100
                
                if status == ProcessingStatus.FAILED:
                    job["completed_at"] = datetime.utcnow()
                    job["error"] = error
                
                logger.info(f"[{job_id}] Status updated: {status} (progress: {job['progress']}%)")

    @staticmethod
    async def process_document_job(
        job_id: str,
        file_path: str,
        file_format: str,
        enable_vlm: bool = False,
        output_format: str = "xlsx",
    ) -> None:
        """
        Обрабатывает документ в рамках задачи.
        Вызывается асинхронно и обновляет статус в процессе.
        """
        try:
            # Обновляем статус на processing
            await JobManager.update_job_status(
                job_id,
                ProcessingStatus.PROCESSING,
                progress=10,
            )

            logger.info(f"[{job_id}] 🚀 Starting document processing")

            # Парсим документ через Docling
            await JobManager.update_job_status(job_id, ProcessingStatus.PROCESSING, progress=20)
            
            document, processing_time = await DoclingService.process_document(
                file_path=file_path,
                file_format=file_format,
                job_id=job_id,
            )
            
            await JobManager.update_job_status(job_id, ProcessingStatus.PROCESSING, progress=50)
            logger.info(f"[{job_id}] ✅ Document parsed")

            # Используем выбранный пользователем формат экспорта
            export_format = output_format
            
            # Экспортируем результат
            await JobManager.update_job_status(job_id, ProcessingStatus.PROCESSING, progress=70)
            
            if export_format == "xlsx":
                # XLSX с таблицами
                logger.info(f"[{job_id}] Extracting tables for XLSX export")
                tables = await DoclingService.extract_tables(document, job_id)
                result_content = await ExportService.export_pdf_to_xlsx(
                    document,
                    tables,
                    job_id,
                )
            elif export_format == "docx":
                # DOCX формат
                logger.info(f"[{job_id}] Exporting to DOCX")
                result_content = await ExportService.export_to_docx(
                    document,
                    job_id,
                )
            else:
                # Markdown для RAG
                logger.info(f"[{job_id}] Exporting to Markdown")
                result_content = await ExportService.export_to_markdown_file(
                    document,
                    job_id,
                )
                if isinstance(result_content, str):
                    result_content = result_content.encode("utf-8")

            await JobManager.update_job_status(job_id, ProcessingStatus.PROCESSING, progress=85)
            logger.info(f"[{job_id}] ✅ Export completed")

            # Сохраняем результат
            await JobManager.update_job_status(job_id, ProcessingStatus.PROCESSING, progress=90)
            
            result_filename = ExportService.get_result_filename(
                original_filename=_jobs_storage[job_id]["file_name"],
                export_format=export_format,
            )
            
            result_path = await FileManager.save_result_file(
                job_id,
                result_content,
                result_filename,
            )

            # Обновляем информацию в задаче
            async with _jobs_lock:
                _jobs_storage[job_id]["result_file"] = result_filename
                _jobs_storage[job_id]["export_format"] = export_format

            # Финализируем задачу
            await JobManager.update_job_status(
                job_id,
                ProcessingStatus.COMPLETED,
                progress=100,
            )
            
            logger.info(f"[{job_id}] ✅ Job completed successfully")

        except Exception as e:
            error_msg = str(e)
            logger.error(f"[{job_id}] ❌ Job failed: {error_msg}")
            await JobManager.update_job_status(
                job_id,
                ProcessingStatus.FAILED,
                error=error_msg,
            )
            # Удаляем временные файлы при ошибке
            FileManager.delete_job_files(job_id)

    @staticmethod
    async def get_all_stats() -> dict:
        """Получает статистику всех обработок."""
        async with _jobs_lock:
            jobs = list(_jobs_storage.values())
        
        total_jobs = len(jobs)
        completed_jobs = sum(1 for j in jobs if j["status"] == ProcessingStatus.COMPLETED)
        failed_jobs = sum(1 for j in jobs if j["status"] == ProcessingStatus.FAILED)
        
        # Статистика по форматам
        format_stats = {}
        for job in jobs:
            fmt = job["file_format"]
            format_stats[fmt] = format_stats.get(fmt, 0) + 1
        
        # Среднее время обработки
        completed_with_time = [
            (j["completed_at"] - j["started_at"]).total_seconds()
            for j in jobs
            if j["status"] == ProcessingStatus.COMPLETED
            and j["started_at"]
            and j["completed_at"]
        ]
        avg_time = sum(completed_with_time) / len(completed_with_time) if completed_with_time else 0
        
        # Процент успеха
        success_rate = (completed_jobs / total_jobs * 100) if total_jobs > 0 else 0
        
        return {
            "total_processed": total_jobs,
            "total_succeeded": completed_jobs,
            "total_failed": failed_jobs,
            "by_format": format_stats,
            "avg_processing_time": avg_time,
            "success_rate": success_rate,
        }

