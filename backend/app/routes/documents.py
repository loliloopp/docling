"""Маршруты для обработки документов."""

import asyncio
import logging
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile, BackgroundTasks
from fastapi.responses import FileResponse

from app.config import settings
from app.models import (
    FormatsResponse,
    ProcessingJobResult,
    ProcessingJobStatus,
    StatsResponse,
    UploadResponse,
)
from app.services import DoclingService, ExportService, JobManager
from app.utils.constants import DocumentFormat, ErrorMessages, ExportFormat, ProcessingStatus
from app.utils.file_manager import FileManager

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    enable_vlm: bool = False,
    output_format: str = "xlsx",
    background_tasks: BackgroundTasks = BackgroundTasks(),
):
    """
    Загружает документ и запускает его обработку.
    
    Поддерживаемые форматы:
    - PDF, DOCX, XLSX, PPTX (документы)
    - PNG, JPG, JPEG, TIFF (изображения)
    
    Результат:
    - PDF → XLSX (с таблицами)
    - Остальные → Markdown (для RAG)
    """
    try:
        # Проверяем имя файла
        if not file.filename:
            raise HTTPException(status_code=400, detail=ErrorMessages.INVALID_FILE_TYPE)
        
        # Проверяем расширение
        if not FileManager.validate_file_extension(file.filename):
            raise HTTPException(
                status_code=400,
                detail=f"{ErrorMessages.INVALID_FILE_TYPE}. Supported: {', '.join(settings.ALLOWED_EXTENSIONS)}",
            )
        
        # Читаем содержимое файла
        file_content = await file.read()
        
        # Проверяем размер
        if len(file_content) > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail=f"{ErrorMessages.FILE_TOO_LARGE}. Max: {settings.MAX_FILE_SIZE / 1024 / 1024:.0f}MB",
            )
        
        # Генерируем job_id и сохраняем файл
        job_id = FileManager.generate_job_id()
        file_path = await FileManager.save_uploaded_file(job_id, file_content, file.filename)
        
        # Определяем формат файла
        file_ext = file.filename.split(".")[-1].upper()
        if file_ext == "JPG":
            file_ext = "JPEG"
        elif file_ext == "TIF":
            file_ext = "TIFF"
        
        # Создаем задачу
        await JobManager.create_job(
            job_id=job_id,
            file_path=str(file_path),
            file_name=file.filename,
            file_format=file_ext,
            enable_vlm=enable_vlm,
            output_format=output_format.lower(),
        )
        
        # Запускаем обработку в фоне
        background_tasks.add_task(
            JobManager.process_document_job,
            job_id=job_id,
            file_path=str(file_path),
            file_format=file_ext,
            enable_vlm=enable_vlm,
            output_format=output_format.lower(),
        )
        
        logger.info(f"[{job_id}] ✅ Upload successful. Processing started in background.")
        
        return UploadResponse(
            job_id=job_id,
            status=ProcessingStatus.PROCESSING,
            message=f"Document uploaded. Processing {file_ext} file...",
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error during upload: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/status/{job_id}", response_model=ProcessingJobStatus)
async def get_processing_status(job_id: str):
    """Получает статус обработки документа."""
    try:
        job_status = await JobManager.get_job_status(job_id)
        
        if not job_status:
            raise HTTPException(status_code=404, detail=ErrorMessages.JOB_NOT_FOUND)
        
        return ProcessingJobStatus(
            job_id=job_id,
            status=job_status["status"],
            progress=job_status["progress"],
            file_name=job_status["file_name"],
            file_format=job_status["file_format"],
            uploaded_at=job_status["uploaded_at"],
            started_at=job_status["started_at"],
            completed_at=job_status["completed_at"],
            error=job_status["error"],
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting status: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/download/{job_id}")
async def download_result(job_id: str):
    """Скачивает результат обработки (XLSX или MD файл)."""
    try:
        job_status = await JobManager.get_job_status(job_id)
        
        if not job_status:
            raise HTTPException(status_code=404, detail=ErrorMessages.JOB_NOT_FOUND)
        
        if job_status["status"] != ProcessingStatus.COMPLETED:
            raise HTTPException(
                status_code=400,
                detail=f"{ErrorMessages.RESULT_NOT_READY}. Status: {job_status['status']}",
            )
        
        result_filename = job_status["result_file"]
        if not result_filename:
            raise HTTPException(status_code=404, detail="Result file not found")
        
        result_path = FileManager.get_file_path(job_id, result_filename, is_upload=False)
        
        if not result_path.exists():
            raise HTTPException(status_code=404, detail=ErrorMessages.FILE_NOT_FOUND)
        
        # Определяем MIME type
        if result_filename.endswith(".xlsx"):
            media_type = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        else:
            media_type = "text/markdown"
        
        logger.info(f"[{job_id}] 📥 Downloading result: {result_filename}")
        
        return FileResponse(
            result_path,
            media_type=media_type,
            filename=result_filename,
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error downloading result: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/stats", response_model=StatsResponse)
async def get_statistics():
    """Получает статистику обработок документов."""
    try:
        stats = await JobManager.get_all_stats()
        return StatsResponse(**stats)
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")


@router.get("/formats", response_model=FormatsResponse)
async def get_supported_formats():
    """Возвращает список поддерживаемых форматов."""
    return FormatsResponse(
        supported=list(DocumentFormat.ALL),
        max_file_size=settings.MAX_FILE_SIZE,
    )


@router.delete("/job/{job_id}")
async def delete_job(job_id: str):
    """Удаляет файлы задачи."""
    try:
        job_status = await JobManager.get_job_status(job_id)
        if not job_status:
            raise HTTPException(status_code=404, detail=ErrorMessages.JOB_NOT_FOUND)
        
        success = FileManager.delete_job_files(job_id)
        if success:
            logger.info(f"[{job_id}] 🗑️ Job files deleted")
            return {"message": "Job deleted successfully"}
        else:
            raise HTTPException(status_code=500, detail="Error deleting job")
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting job: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

