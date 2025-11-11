"""Сервис для обработки документов через Docling."""

import asyncio
import logging
from pathlib import Path
from typing import Optional

from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import InputFormat
from docling_core.types.doc import DoclingDocument, TableItem

from app.config import settings
from app.utils.constants import DocumentFormat, ExportFormat

logger = logging.getLogger(__name__)


class DoclingService:
    """Сервис для работы с Docling."""

    _converter: Optional[DocumentConverter] = None
    _initialized: bool = False

    @classmethod
    async def get_converter(cls) -> DocumentConverter:
        """Получает или инициализирует DocumentConverter."""
        if cls._converter is None:
            def init_converter():
                logger.info("🔧 Initializing Docling DocumentConverter...")
                converter = DocumentConverter()
                logger.info("✅ Docling DocumentConverter initialized")
                return converter

            cls._converter = await asyncio.to_thread(init_converter)
        return cls._converter

    @classmethod
    async def process_document(
        cls,
        file_path: Path,
        file_format: str,
        job_id: str,
        progress_callback=None,
    ) -> tuple[DoclingDocument, float]:
        """
        Обрабатывает документ через Docling.
        
        Args:
            file_path: Путь к файлу
            file_format: Формат файла (PDF, DOCX и т.д.)
            job_id: ID задачи для логирования
            progress_callback: Функция для обновления прогресса
            
        Returns:
            Кортеж (DoclingDocument, время_обработки_в_сек)
        """
        try:
            logger.info(f"[{job_id}] 📄 Starting Docling processing for {file_format}")
            
            # Получаем converter
            converter = await cls.get_converter()
            
            # Обработка асинхронно
            def process():
                import time
                start_time = time.time()
                
                # Конвертируем документ (docling 2.61.1 автоматически выбирает pipeline)
                result = converter.convert(
                    str(file_path),
                )
                
                processing_time = time.time() - start_time
                logger.info(f"[{job_id}] ✅ Docling processing completed in {processing_time:.2f}s")
                
                return result.document, processing_time
            
            doc, processing_time = await asyncio.to_thread(process)
            return doc, processing_time
            
        except Exception as e:
            logger.error(f"[{job_id}] ❌ Error processing document: {str(e)}")
            raise

    @classmethod
    async def export_to_markdown(
        cls,
        document: DoclingDocument,
        job_id: str,
    ) -> str:
        """
        Экспортирует документ в Markdown.
        Используется для всех форматов кроме PDF.
        
        Args:
            document: DoclingDocument объект
            job_id: ID задачи
            
        Returns:
            Markdown текст
        """
        try:
            logger.info(f"[{job_id}] 📝 Exporting to Markdown")
            
            def export():
                return document.export_to_markdown()
            
            markdown = await asyncio.to_thread(export)
            logger.info(f"[{job_id}] ✅ Markdown export completed ({len(markdown)} chars)")
            return markdown
            
        except Exception as e:
            logger.error(f"[{job_id}] ❌ Error exporting to markdown: {str(e)}")
            raise

    @classmethod
    async def extract_tables(
        cls,
        document: DoclingDocument,
        job_id: str,
    ) -> list[dict]:
        """
        Извлекает таблицы из документа.
        Используется для преобразования PDF в XLSX.
        
        Args:
            document: DoclingDocument объект
            job_id: ID задачи
            
        Returns:
            Список таблиц
        """
        try:
            logger.info(f"[{job_id}] 📊 Extracting tables")
            
            tables = []
            
            # Итерируемся по элементам документа
            for item in document.export_to_iterable():
                if isinstance(item, TableItem):
                    # Извлекаем таблицу
                    table_data = cls._table_to_dict(item)
                    tables.append({
                        "title": f"Table {len(tables) + 1}",
                        "data": table_data,
                        "item": item,
                    })
            
            logger.info(f"[{job_id}] ✅ Extracted {len(tables)} tables")
            return tables
            
        except Exception as e:
            logger.error(f"[{job_id}] ❌ Error extracting tables: {str(e)}")
            return []

    @staticmethod
    def _table_to_dict(table_item: TableItem) -> list[dict]:
        """Преобразует TableItem в список словарей для DataFrame."""
        try:
            if table_item.data:
                # Получаем markdown таблицу и парсим её
                markdown = table_item.export_to_markdown()
                rows = []
                
                # Простой парсинг markdown таблицы
                lines = markdown.strip().split("\n")
                if len(lines) >= 2:
                    # Первая строка - заголовок
                    headers = [h.strip() for h in lines[0].split("|")[1:-1]]
                    # Остальные строки - данные
                    for line in lines[2:]:
                        cells = [c.strip() for c in line.split("|")[1:-1]]
                        if cells:
                            rows.append(dict(zip(headers, cells)))
                
                return rows if rows else []
            return []
        except Exception as e:
            logger.warning(f"Failed to convert table: {e}")
            return []

