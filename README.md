# Docling Document Processor 📄

Полнофункциональное веб-приложение для обработки документов с использованием **Docling** - передовой технологии для парсинга документов.

## 🎯 Возможности

- **PDF → XLSX**: Автоматическое извлечение таблиц из PDF в Excel
- **Любые форматы → Markdown**: Конвертация документов в Markdown для использования в RAG-системах
- **Поддерживаемые форматы**: PDF, DOCX, XLSX, PPTX, PNG, JPG, JPEG, TIFF
- **OCR для изображений**: Автоматическое распознавание текста со сканированных документов
- **Real-time обработка**: Отслеживание прогресса в реальном времени
- **Статистика**: Полная информация о всех обработанных документах

## 📋 Системные требования

- Python 3.10+
- Node.js 18+
- 4GB RAM (рекомендуется)
- GPU (опционально, для ускорения)

## 🚀 Быстрый старт

### Backend Setup

```bash
# Перейти в папку backend
cd backend

# Создать виртуальное окружение
python -m venv venv

# Активировать виртуальное окружение
# На Windows:
venv\Scripts\activate
# На macOS/Linux:
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
python -m app.main
```

Backend будет доступен на `http://localhost:8000`

### Frontend Setup

```bash
# Перейти в папку frontend
cd frontend

# Установить зависимости
npm install

# Запустить dev сервер
npm run dev
```

Frontend будет доступен на `http://localhost:5200`

## 📁 Структура проекта

```
docling-processor/
├── backend/                    # Python FastAPI приложение
│   ├── app/
│   │   ├── routes/            # API endpoints
│   │   ├── services/          # Бизнес-логика (Docling, экспорт)
│   │   ├── models/            # Pydantic модели
│   │   └── utils/             # Утилиты (логирование, файлы)
│   └── requirements.txt        # Python зависимости
│
├── frontend/                   # React + TypeScript приложение
│   ├── src/
│   │   ├── widgets/           # React компоненты
│   │   ├── shared/            # Общие утилиты и константы
│   │   └── App.tsx            # Главный компонент
│   └── package.json           # Node.js зависимости
```

## 🔌 API Endpoints

### Upload документ
```http
POST /api/upload
Content-Type: multipart/form-data

file: <document_file>
enable_vlm: true/false
```

**Response:**
```json
{
  "job_id": "unique-job-id",
  "status": "processing",
  "message": "Document uploaded. Processing PDF file..."
}
```

### Получить статус обработки
```http
GET /api/status/{job_id}
```

**Response:**
```json
{
  "job_id": "unique-job-id",
  "status": "processing",
  "progress": 50,
  "file_name": "document.pdf",
  "file_format": "PDF",
  "uploaded_at": "2024-01-01T12:00:00Z",
  "started_at": "2024-01-01T12:00:01Z",
  "completed_at": null,
  "error": null
}
```

### Скачать результат
```http
GET /api/download/{job_id}
```

**Response:** Бинарный файл (XLSX или MD)

### Получить статистику
```http
GET /api/stats
```

**Response:**
```json
{
  "total_processed": 42,
  "total_succeeded": 40,
  "total_failed": 2,
  "by_format": {
    "PDF": 20,
    "DOCX": 15,
    "XLSX": 7
  },
  "avg_processing_time": 15.5,
  "success_rate": 95.24
}
```

### Получить поддерживаемые форматы
```http
GET /api/formats
```

## 🔧 Конфигурация

### Backend (.env)
```env
HOST=0.0.0.0
PORT=8000
DEBUG=true

# OCR Configuration
ENABLE_OCR=true
DOCLING_LAYOUT_MODEL=heron

# File Limits
MAX_FILE_SIZE=104857600  # 100MB

# VLM API (опционально)
VLM_API_URL=http://localhost:8001
```

### Frontend (.env.local)
```env
VITE_API_URL=http://localhost:8000
```

## 🐳 Docker

### Собрать образ
```bash
docker build -t docling-processor:latest .
```

### Запустить контейнер
```bash
docker run -p 8000:8000 -v $(pwd)/uploads:/app/uploads -v $(pwd)/results:/app/results docling-processor:latest
```

## 📊 Технологический стек

### Backend
- **FastAPI** - современный веб-фреймворк для Python
- **Docling** - передовая технология для парсинга документов
- **Pydantic** - валидация данных
- **Pandas** - обработка таблиц
- **Uvicorn** - ASGI сервер

### Frontend
- **React 19** - UI библиотека
- **TypeScript** - статическая типизация
- **Vite** - быстрая сборка
- **Ant Design** - UI компоненты
- **React Query** - управление состоянием запросов
- **Recharts** - графики и статистика

## 🎨 UI Features

- **Responsive Design** - работает на всех размерах экранов
- **Real-time Updates** - автоматическое обновление статуса
- **Progress Tracking** - подробное отслеживание прогресса
- **Error Handling** - информативные сообщения об ошибках
- **Dark Mode Support** - поддержка темной темы

## 📈 Performance

- Асинхронная обработка документов
- Кэширование результатов
- Оптимизированная загрузка больших файлов
- Автоматическая очистка старых файлов

## 🔒 Безопасность

- Валидация типов файлов
- Ограничение размера файлов
- Таймауты обработки
- Логирование всех операций

## 🐛 Troubleshooting

### Backend не стартует
```bash
# Проверить Python версию
python --version  # должно быть 3.10+

# Переустановить зависимости
pip install --upgrade -r requirements.txt
```

### Frontend подключается к неправильному API
```bash
# Проверить VITE_API_URL в .env.local
# Должно быть http://localhost:8000
```

### CORS ошибки
```bash
# Backend уже настроен для CORS от localhost:3000 и localhost:5173
# Если нужно другое origin, добавить в backend/app/config.py
```

## 📝 Лицензия

Этот проект использует Docling, лицензирован как open source.

## 🤝 Контрибьютинг

Pull requests приветствуются! Пожалуйста:
1. Fork репозиторий
2. Создать feature branch
3. Commit изменения
4. Push в branch
5. Открыть Pull Request

## 📞 Поддержка

- **Issues**: Откройте issue на GitHub
- **Documentation**: https://ds4sd.github.io/docling/
- **Docling Repo**: https://github.com/docling-project/docling

---

**Created with ❤️ for document processing**

