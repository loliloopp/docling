"""Pydantic модели для работы с задачами обработки документов."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ProcessingJobStatus(BaseModel):
    """Статус обработки задачи."""

    job_id: str = Field(..., description="Уникальный идентификатор задачи")
    status: str = Field(..., description="Текущий статус (pending/processing/completed/failed)")
    progress: int = Field(default=0, ge=0, le=100, description="Прогресс обработки (0-100)")
    file_name: str = Field(..., description="Имя исходного файла")
    file_format: str = Field(..., description="Формат документа")
    uploaded_at: datetime = Field(default_factory=datetime.utcnow, description="Время загрузки")
    started_at: Optional[datetime] = Field(None, description="Время начала обработки")
    completed_at: Optional[datetime] = Field(None, description="Время завершения")
    error: Optional[str] = Field(None, description="Сообщение об ошибке, если произошла")


class ProcessingJobResult(BaseModel):
    """Результат обработки задачи."""

    job_id: str = Field(..., description="Уникальный идентификатор задачи")
    file_name: str = Field(..., description="Имя результирующего файла")
    export_format: str = Field(..., description="Формат результата (xlsx/md)")
    file_size: int = Field(..., description="Размер результирующего файла в байтах")
    download_url: str = Field(..., description="URL для скачивания результата")


class UploadRequest(BaseModel):
    """Запрос на загрузку и обработку документа."""

    enable_vlm: bool = Field(default=False, description="Использовать VLM для анализа")


class UploadResponse(BaseModel):
    """Ответ на загрузку документа."""

    job_id: str = Field(..., description="Уникальный идентификатор задачи")
    status: str = Field(default="processing", description="Начальный статус")
    message: str = Field(..., description="Информационное сообщение")


class StatsResponse(BaseModel):
    """Статистика обработок."""

    total_processed: int = Field(default=0, description="Всего обработано документов")
    total_succeeded: int = Field(default=0, description="Успешно обработано")
    total_failed: int = Field(default=0, description="Ошибок при обработке")
    by_format: dict[str, int] = Field(default_factory=dict, description="Количество по форматам")
    avg_processing_time: float = Field(default=0, description="Среднее время обработки (сек)")
    success_rate: float = Field(default=0, ge=0, le=100, description="Процент успеха")


class FormatsResponse(BaseModel):
    """Информация о поддерживаемых форматах."""

    supported: list[str] = Field(..., description="Список поддерживаемых форматов")
    max_file_size: int = Field(..., description="Максимальный размер файла в байтах")

