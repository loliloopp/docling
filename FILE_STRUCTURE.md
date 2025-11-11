# 📁 Complete Project File Structure

Полная структура файлов проекта Docling Document Processor.

```
docling-processor/
│
├── 📄 README.md                    # Главная документация проекта
├── 📄 QUICKSTART.md                # Быстрый старт (5 минут)
├── 📄 SETUP.md                     # Детальная инструкция установки
├── 📄 ИНСТРУКЦИЯ.md                # Инструкция на русском языке
├── 📄 DEVELOPMENT.md               # Руководство разработки
├── 📄 ARCHITECTURE.md              # Архитектура проекта
├── 📄 TESTING.md                   # Руководство тестирования
├── 📄 CONTRIBUTING.md              # Инструкции для контрибьютеров
├── 📄 STATUS.md                    # Текущий статус проекта
├── 📄 FILE_STRUCTURE.md            # Этот файл
│
├── 🔧 Makefile                     # Удобные команды для разработки
├── 🔧 start-dev.bat                # Скрипт запуска для Windows
├── 🔧 start-dev.sh                 # Скрипт запуска для Linux/Mac
├── 🔧 .gitignore                   # Git ignore правила
│
├── 📁 backend/                     # Backend приложение (Python/FastAPI)
│   ├── app/                        # Основной пакет приложения
│   │   ├── __init__.py             # Package инициализация
│   │   ├── main.py                 # FastAPI приложение (⭐ Entry Point)
│   │   ├── config.py               # Конфигурация (settings)
│   │   │
│   │   ├── routes/                 # API endpoints
│   │   │   ├── __init__.py
│   │   │   └── documents.py        # Endpoints для обработки документов
│   │   │                            # - POST /api/upload
│   │   │                            # - GET /api/status/{job_id}
│   │   │                            # - GET /api/download/{job_id}
│   │   │                            # - GET /api/stats
│   │   │                            # - GET /api/formats
│   │   │                            # - DELETE /api/job/{job_id}
│   │   │
│   │   ├── services/               # Бизнес-логика
│   │   │   ├── __init__.py
│   │   │   ├── docling_service.py  # Обработка документов
│   │   │   │                        # - process_document()
│   │   │   │                        # - extract_tables()
│   │   │   │                        # - export_to_markdown()
│   │   │   │
│   │   │   ├── export_service.py   # Экспорт в различные форматы
│   │   │   │                        # - export_pdf_to_xlsx()
│   │   │   │                        # - export_to_markdown_file()
│   │   │   │                        # - determine_export_format()
│   │   │   │
│   │   │   └── job_manager.py      # Управление задачами
│   │   │                            # - create_job()
│   │   │                            # - update_job_status()
│   │   │                            # - process_document_job()
│   │   │                            # - get_all_stats()
│   │   │
│   │   ├── models/                 # Pydantic моделей
│   │   │   ├── __init__.py
│   │   │   └── job.py              # TODO: JobStatus модель
│   │   │
│   │   └── utils/                  # Утилиты
│   │       ├── __init__.py
│   │       ├── constants.py        # Константы и enum
│   │       │                        # - DocumentFormat
│   │       │                        # - ExportFormat
│   │       │                        # - ProcessingStatus
│   │       │
│   │       ├── file_manager.py     # Работа с файлами
│   │       │                        # - save_uploaded_file()
│   │       │                        # - save_result_file()
│   │       │                        # - delete_job_files()
│   │       │
│   │       └── logger.py           # Логирование
│   │                                # - setup_logging()
│   │
│   ├── Dockerfile                  # Docker конфигурация
│   ├── requirements.txt            # Python зависимости
│   └── .env.example                # Пример .env файла
│
├── 📁 frontend/                    # Frontend приложение (React/TypeScript)
│   ├── src/
│   │   ├── App.tsx                 # Главный компонент приложения ⭐
│   │   │                            # - Layout с Header и Content
│   │   │                            # - Grid для Upload, Processing, Stats
│   │   │                            # - React Query Provider
│   │   │
│   │   ├── App.css                 # Главные стили приложения
│   │   │                            # - Grid layout
│   │   │                            # - Card styles
│   │   │                            # - Responsive design
│   │   │
│   │   ├── main.tsx                # Entry point (React DOM render)
│   │   ├── index.css               # Глобальные стили
│   │   │
│   │   ├── widgets/                # Основные компоненты страницы
│   │   │   ├── upload-widget/      # Загрузка документов
│   │   │   │   ├── index.tsx       # UploadWidget компонент
│   │   │   │   └── ui/
│   │   │   │       ├── upload-zone.tsx  # Drag & drop зона
│   │   │   │       └── index.ts    # Экспорты
│   │   │   │
│   │   │   ├── processing-widget/  # Обработка и статус
│   │   │   │   ├── index.tsx       # ProcessingWidget компонент
│   │   │   │   └── ui/
│   │   │   │       ├── progress-bar.tsx    # Полоса прогресса
│   │   │   │       ├── result-preview.tsx # Предпросмотр результата
│   │   │   │       └── index.ts    # Экспорты
│   │   │   │
│   │   │   └── stats-widget/       # Статистика
│   │   │       ├── index.tsx       # StatsWidget компонент ⭐
│   │   │       └── ui/
│   │   │           ├── stats-cards.tsx # Карточки статистики
│   │   │           └── index.ts    # Экспорты
│   │   │
│   │   └── shared/                 # Общие модули
│   │       ├── api/                # HTTP клиент и API
│   │       │   ├── client.ts       # Axios инстанс + React Query ⭐
│   │       │   ├── document-api.ts # API методы и типы
│   │       │   └── index.ts        # Экспорты
│   │       │
│   │       ├── constants/          # Константы
│   │       │   ├── formats.ts      # Форматы документов и экспорта
│   │       │   └── index.ts        # Экспорты
│   │       │
│   │       ├── lib/                # Утилиты
│   │       │   ├── file-utils.ts  # Функции для работы с файлами
│   │       │   │                  # - formatFileSize()
│   │       │   │                  # - formatDate()
│   │       │   │                  # - formatDuration()
│   │       │   │                  # - downloadFile()
│   │       │   └── index.ts       # Экспорты
│   │       │
│   │       ├── types/              # TypeScript типы
│   │       │   └── index.ts        # Основные интерфейсы
│   │       │
│   │       ├── ui/                 # UI компоненты
│   │       │   ├── components/     # Компоненты
│   │       │   │   ├── header.tsx  # Header с навигацией
│   │       │   │   └── index.ts    # Экспорты
│   │       │   └── index.ts        # Экспорты
│   │       │
│   │       └── index.ts            # Главный экспорт всех shared
│   │
│   ├── assets/                     # Статические ресурсы
│   │   └── react.svg               # React logo
│   │
│   ├── public/                     # Публичные файлы
│   │   └── vite.svg                # Vite logo
│   │
│   ├── package.json                # Node.js зависимости ⭐
│   │                                # - react@19.1.1
│   │                                # - typescript@5.9.3
│   │                                # - antd@5.28.0
│   │                                # - @tanstack/react-query@5.90.7
│   │
│   ├── package-lock.json           # Зафиксированные версии пакетов
│   ├── tsconfig.json               # TypeScript конфигурация
│   ├── tsconfig.app.json           # App TypeScript конфигурация
│   ├── tsconfig.node.json          # Node TypeScript конфигурация
│   ├── vite.config.ts              # Vite конфигурация
│   ├── eslint.config.js            # ESLint конфигурация
│   ├── README.md                   # Frontend README
│   └── .env.local.example          # Пример .env.local
│
├── 📁 logs/                        # Логи приложения (создается при запуске)
│   └── app.log                     # Основной лог файл
│
├── 📁 uploads/                     # Загруженные файлы (создается при запуске)
│   └── {job_id}/                   # Папка для каждой задачи
│       └── {original_filename}     # Загруженный файл
│
├── 📁 results/                     # Результаты обработки (создается при запуске)
│   └── {job_id}/                   # Папка для каждой задачи
│       └── {result_filename}.xlsx  # Результат в XLSX или MD
│
└── 📁 tests/                       # Тесты (готово для создания)
    ├── test_docling_service.py     # Unit тесты Docling service
    ├── test_export_service.py      # Unit тесты Export service
    ├── test_job_manager.py         # Unit тесты Job manager
    └── test_api_integration.py     # Integration тесты API
```

## 📊 Файлы по Категориям

### 📚 Документация (9 файлов)
- README.md
- QUICKSTART.md
- SETUP.md
- ИНСТРУКЦИЯ.md
- DEVELOPMENT.md
- ARCHITECTURE.md
- TESTING.md
- CONTRIBUTING.md
- STATUS.md
- FILE_STRUCTURE.md

### 🔧 Конфигурация (5 файлов)
- Makefile
- start-dev.bat
- start-dev.sh
- .gitignore
- backend/Dockerfile

### 🐍 Backend Python (11 файлов)
- backend/app/main.py
- backend/app/config.py
- backend/app/routes/documents.py
- backend/app/services/docling_service.py
- backend/app/services/export_service.py
- backend/app/services/job_manager.py
- backend/app/utils/constants.py
- backend/app/utils/file_manager.py
- backend/app/utils/logger.py
- backend/requirements.txt
- + __init__.py файлы (5)

### ⚛️ Frontend TypeScript/React (16 файлов)
- frontend/src/App.tsx
- frontend/src/App.css
- frontend/src/main.tsx
- frontend/src/index.css
- frontend/src/widgets/*.tsx (6 компонентов)
- frontend/src/shared/api/*.ts
- frontend/src/shared/constants/*.ts
- frontend/src/shared/lib/*.ts
- frontend/src/shared/types/*.ts
- frontend/src/shared/ui/*.ts
- frontend/package.json
- frontend/tsconfig.json
- frontend/vite.config.ts
- + index.ts файлы (5)

---

## 📈 Статистика

- **Всего файлов**: ~80+
- **Python файлов**: 15
- **TypeScript/React файлов**: 20
- **Файлов документации**: 10
- **Config файлов**: 5
- **Всего кода**: ~2000 строк
- **Всего документации**: ~3000 строк

---

## 🚀 Ключевые Файлы для Запуска

### Порядок запуска:
1. **backend/app/main.py** - запускает FastAPI сервер
2. **frontend/src/main.tsx** - запускает React приложение
3. **start-dev.bat** или **start-dev.sh** - автоматический запуск обоих

---

## 📝 Добавление Нового Функционала

### Для Backend:
```
backend/app/services/ → Добавить новый сервис
backend/app/routes/   → Добавить новый endpoint
backend/app/utils/    → Добавить утилиты
```

### Для Frontend:
```
frontend/src/widgets/ → Добавить новый widget
frontend/src/shared/  → Расширить shared функционал
frontend/src/         → Обновить App.tsx если нужно
```

---

## 🔍 Как Найти Нужное

| Нужно найти | Где искать |
|-----------|-----------|
| API endpoint | `backend/app/routes/documents.py` |
| Обработка документа | `backend/app/services/docling_service.py` |
| Экспорт в Excel | `backend/app/services/export_service.py` |
| Управление задачами | `backend/app/services/job_manager.py` |
| Upload компонент | `frontend/src/widgets/upload-widget/` |
| Processing статус | `frontend/src/widgets/processing-widget/` |
| Статистика | `frontend/src/widgets/stats-widget/` |
| API клиент | `frontend/src/shared/api/document-api.ts` |
| Константы | `backend/app/utils/constants.py` или `frontend/src/shared/constants/` |
| Логирование | `backend/app/utils/logger.py` |
| Файловые операции | `backend/app/utils/file_manager.py` |

---

**Структура спроектирована для легкого понимания и расширения!** 🎯

