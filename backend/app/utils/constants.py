"""Константы приложения."""

# Статусы обработки
class ProcessingStatus:
    """Возможные статусы обработки документов."""

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

    ALL = [PENDING, PROCESSING, COMPLETED, FAILED]


# Форматы документов
class DocumentFormat:
    """Поддерживаемые форматы документов."""

    PDF = "PDF"
    DOCX = "DOCX"
    XLSX = "XLSX"
    PPTX = "PPTX"
    PNG = "PNG"
    JPG = "JPG"
    JPEG = "JPEG"
    TIFF = "TIFF"
    TIF = "TIF"

    ALL = [PDF, DOCX, XLSX, PPTX, PNG, JPG, JPEG, TIFF, TIF]


# Форматы экспорта результатов
class ExportFormat:
    """Форматы экспорта результатов."""

    XLSX = "xlsx"
    MD = "md"


# Сообщения об ошибках
class ErrorMessages:
    """Константы ошибок."""

    FILE_NOT_FOUND = "Файл не найден"
    INVALID_FILE_TYPE = "Неподдерживаемый тип файла"
    FILE_TOO_LARGE = "Файл слишком большой"
    PROCESSING_FAILED = "Ошибка при обработке документа"
    RESULT_NOT_READY = "Результат еще не готов"
    JOB_NOT_FOUND = "Задача не найдена"

