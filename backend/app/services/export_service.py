"""Сервис для экспорта результатов обработки документов."""

import logging
from io import BytesIO
from pathlib import Path

import pandas as pd
from docling_core.types.doc import DoclingDocument
from docx import Document
from docx.shared import Pt, RGBColor, Inches

from app.utils.constants import DocumentFormat, ExportFormat

logger = logging.getLogger(__name__)


class ExportService:
    """Сервис для экспорта результатов."""

    @staticmethod
    async def export_pdf_to_xlsx(
        document: DoclingDocument,
        tables: list[dict],
        job_id: str,
    ) -> bytes:
        """
        Экспортирует PDF документ в XLSX формат.
        Каждая таблица переходит в отдельный лист.
        
        Args:
            document: DoclingDocument объект
            tables: Список извлеченных таблиц
            job_id: ID задачи
            
        Returns:
            Bytes XLSX файла
        """
        try:
            logger.info(f"[{job_id}] 📊 Exporting PDF to XLSX")
            
            # Создаем Excel writer
            output = BytesIO()
            
            with pd.ExcelWriter(output, engine="openpyxl") as writer:
                # Если есть таблицы, создаем листы для каждой
                if tables:
                    for idx, table in enumerate(tables):
                        sheet_name = f"Table_{idx + 1}"[:31]  # Excel ограничение 31 символ
                        
                        try:
                            # Преобразуем в DataFrame
                            if isinstance(table["data"], list) and table["data"]:
                                df = pd.DataFrame(table["data"])
                            else:
                                df = pd.DataFrame()
                            
                            if not df.empty:
                                df.to_excel(writer, sheet_name=sheet_name, index=False)
                                logger.info(f"[{job_id}] Added table to sheet: {sheet_name}")
                        except Exception as e:
                            logger.warning(f"[{job_id}] Could not add table {idx}: {e}")
                
                # Создаем лист с содержимым документа (текст)
                try:
                    content_md = document.export_to_markdown()
                    # Ограничиваем размер текста
                    content_preview = content_md[:5000]
                    df_content = pd.DataFrame({
                        "Content": [content_preview],
                    })
                    df_content.to_excel(writer, sheet_name="Content", index=False)
                    logger.info(f"[{job_id}] Added content sheet")
                except Exception as e:
                    logger.warning(f"[{job_id}] Could not add content sheet: {e}")
            
            # Получаем bytes
            output.seek(0)
            xlsx_bytes = output.getvalue()
            logger.info(f"[{job_id}] ✅ XLSX export completed ({len(xlsx_bytes)} bytes)")
            
            return xlsx_bytes
            
        except Exception as e:
            logger.error(f"[{job_id}] ❌ Error exporting to XLSX: {str(e)}")
            raise

    @staticmethod
    async def export_to_docx(
        document: DoclingDocument,
        job_id: str,
    ) -> bytes:
        """
        Экспортирует документ в DOCX формат.
        
        Args:
            document: DoclingDocument объект
            job_id: ID задачи
            
        Returns:
            Bytes DOCX файла
        """
        try:
            logger.info(f"[{job_id}] 📄 Exporting to DOCX")
            
            # Создаем новый Word документ
            doc = Document()
            
            # Экспортируем как markdown и парсим в DOCX
            markdown = document.export_to_markdown()
            
            # Простое добавление текста (markdown форматирование не поддерживается в python-docx)
            for paragraph in markdown.split('\n'):
                if paragraph.strip():
                    if paragraph.startswith('#'):
                        # Заголовок
                        level = len(paragraph) - len(paragraph.lstrip('#'))
                        text = paragraph.lstrip('# ').strip()
                        doc.add_heading(text, level=min(level, 9))
                    elif paragraph.startswith('-') or paragraph.startswith('*'):
                        # Список
                        text = paragraph.lstrip('-* ').strip()
                        doc.add_paragraph(text, style='List Bullet')
                    else:
                        # Обычный текст
                        doc.add_paragraph(paragraph)
            
            # Сохраняем в BytesIO
            output = BytesIO()
            doc.save(output)
            output.seek(0)
            docx_bytes = output.getvalue()
            
            logger.info(f"[{job_id}] ✅ DOCX export completed ({len(docx_bytes)} bytes)")
            
            return docx_bytes
            
        except Exception as e:
            logger.error(f"[{job_id}] ❌ Error exporting to DOCX: {str(e)}")
            raise

    @staticmethod
    async def export_to_markdown_file(
        document: DoclingDocument,
        job_id: str,
    ) -> str:
        """
        Экспортирует документ в Markdown формат.
        Используется для всех типов документов для RAG.
        
        Args:
            document: DoclingDocument объект
            job_id: ID задачи
            
        Returns:
            Markdown текст
        """
        try:
            logger.info(f"[{job_id}] 📝 Exporting to Markdown for RAG")
            
            markdown = document.export_to_markdown()
            logger.info(f"[{job_id}] ✅ Markdown export completed ({len(markdown)} chars)")
            
            return markdown
            
        except Exception as e:
            logger.error(f"[{job_id}] ❌ Error exporting to Markdown: {str(e)}")
            raise

    @staticmethod
    def determine_export_format(file_format: str) -> str:
        """
        Определяет формат экспорта на основе формата входного файла.
        
        Args:
            file_format: Формат исходного файла
            
        Returns:
            Формат экспорта (xlsx или md)
        """
        if file_format == DocumentFormat.PDF:
            return ExportFormat.XLSX
        else:
            return ExportFormat.MD

    @staticmethod
    def get_result_filename(original_filename: str, export_format: str) -> str:
        """
        Генерирует имя файла результата.
        
        Args:
            original_filename: Имя исходного файла
            export_format: Формат экспорта
            
        Returns:
            Имя файла результата
        """
        name_without_ext = Path(original_filename).stem
        return f"{name_without_ext}_result.{export_format}"

