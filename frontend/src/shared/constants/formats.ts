export const DOCUMENT_FORMATS = {
  PDF: 'PDF',
  DOCX: 'DOCX',
  XLSX: 'XLSX',
  PPTX: 'PPTX',
  PNG: 'PNG',
  JPG: 'JPG',
  JPEG: 'JPEG',
  TIFF: 'TIFF',
  TIF: 'TIF',
} as const;

export const FORMAT_LABELS: Record<string, string> = {
  PDF: 'PDF документ',
  DOCX: 'Word документ',
  XLSX: 'Excel таблица',
  PPTX: 'PowerPoint презентация',
  PNG: 'PNG изображение',
  JPG: 'JPG изображение',
  JPEG: 'JPEG изображение',
  TIFF: 'TIFF изображение',
  TIF: 'TIF изображение',
};

export const PROCESSING_STATUS = {
  PENDING: 'pending',
  PROCESSING: 'processing',
  COMPLETED: 'completed',
  FAILED: 'failed',
} as const;

export const STATUS_LABELS: Record<string, string> = {
  pending: 'Ожидание',
  processing: 'Обработка',
  completed: 'Завершено',
  failed: 'Ошибка',
};

export const EXPORT_FORMATS = {
  XLSX: 'xlsx',
  MD: 'md',
} as const;

export const EXPORT_FORMAT_LABELS: Record<string, string> = {
  xlsx: 'Excel (XLSX)',
  md: 'Markdown (MD)',
};

