# 🛠️ Development Guide

Руководство для разработчиков, внесения изменений и расширения функционала.

## 📐 Архитектура проекта

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (React/TypeScript)             │
│                    http://localhost:5173                    │
└─────────────────────────────────────────────────────────────┘
                              ↓
                    HTTP API (Axios Client)
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                 Backend (FastAPI/Python)                    │
│                   http://localhost:8000                     │
│  ┌─────────────────────────────────────────────────────┐   │
│  │            Docling Document Converter              │   │
│  │  PDF/DOCX/etc → DoclingDocument (структурированные │   │
│  │              данные документа)                      │   │
│  └─────────────────────────────────────────────────────┘   │
│                        ↓                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           Export Service                           │   │
│  │  PDF → XLSX (tables)                               │   │
│  │  Другие → Markdown (RAG)                           │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Структура Backend

```
backend/app/
├── main.py                    # FastAPI приложение и конфигурация
├── config.py                  # Настройки приложения
├── routes/
│   └── documents.py           # API endpoints
├── services/
│   ├── docling_service.py     # Работа с Docling
│   ├── export_service.py      # Экспорт в XLSX/MD
│   └── job_manager.py         # Управление задачами
├── models/
│   └── job.py                 # Pydantic моделей (TODO)
└── utils/
    ├── constants.py           # Константы и enum
    ├── file_manager.py        # Работа с файлами
    └── logger.py              # Логирование
```

## 📁 Структура Frontend

```
frontend/src/
├── App.tsx                    # Главный компонент
├── App.css                    # Главные стили
├── main.tsx                   # Entry point
├── widgets/                   # Основные компоненты страницы
│   ├── upload-widget/         # Загрузка файлов
│   ├── processing-widget/     # Статус обработки
│   └── stats-widget/          # Статистика
└── shared/
    ├── api/                   # API клиент и типы
    ├── constants/             # Константы и конфиги
    ├── lib/                   # Утилиты (форматирование, файлы)
    ├── types/                 # TypeScript типы
    └── ui/                    # UI компоненты
        └── components/        # Header, etc
```

## 🔄 Data Flow

### Upload → Processing → Download

```
1. Frontend: User uploads file
   └→ POST /api/upload (FormData)
   
2. Backend: Create Job
   └→ _jobs_storage[job_id] = {...}
   └→ Run processing in background
   
3. Backend: Process Document
   └→ DocumentConverter.convert()
   └→ Extract tables (if PDF)
   └→ Export to XLSX or MD
   └→ Save result file
   
4. Frontend: Poll status
   └→ GET /api/status/{job_id} (every 2s)
   └→ Update progress bar
   └→ Show result when completed
   
5. Frontend: Download result
   └→ GET /api/download/{job_id}
   └→ Browser downloads file
```

## 🚀 Добавление новой функции

### Пример: Добавить поддержку JSON экспорта

#### 1. Backend - Обновить ExportService

```python
# backend/app/services/export_service.py

@staticmethod
async def export_to_json(
    document: DoclingDocument,
    job_id: str,
) -> str:
    """Export document to JSON format."""
    try:
        logger.info(f"[{job_id}] Exporting to JSON")
        json_str = document.export_to_json()
        return json_str
    except Exception as e:
        logger.error(f"[{job_id}] Error: {e}")
        raise

# Обновить determine_export_format
@staticmethod
def determine_export_format(file_format: str) -> str:
    if file_format == DocumentFormat.PDF:
        return ExportFormat.XLSX
    elif file_format in [DocumentFormat.DOCX, DocumentFormat.PPTX]:
        return ExportFormat.JSON  # NEW!
    else:
        return ExportFormat.MD
```

#### 2. Backend - Обновить JobManager

```python
# backend/app/services/job_manager.py

# В process_document_job методе:
elif export_format == "json":
    result_content = await ExportService.export_to_json(
        document,
        job_id,
    )
    if isinstance(result_content, str):
        result_content = result_content.encode("utf-8")
```

#### 3. Frontend - Обновить API типы

```typescript
// frontend/src/shared/constants/formats.ts

export const EXPORT_FORMATS = {
  XLSX: 'xlsx',
  MD: 'md',
  JSON: 'json',  // NEW!
} as const;

export const EXPORT_FORMAT_LABELS: Record<string, string> = {
  xlsx: 'Excel (XLSX)',
  md: 'Markdown (MD)',
  json: 'JSON',  // NEW!
};
```

#### 4. Frontend - Обновить UI

```typescript
// frontend/src/widgets/processing-widget/ui/result-preview.tsx

{exportFormat === 'json' && (
  <p style={{ fontSize: '12px', color: '#8c8c8c' }}>
    Document exported as structured JSON
  </p>
)}
```

## 🧪 Тестирование

### Backend Testing

```bash
# Создать test файл
backend/test_documents.py

# Запустить тесты
cd backend
python -m pytest test_documents.py -v
```

### Frontend Testing

```bash
# Создать компонентный тест
frontend/src/__tests__/App.test.tsx

# Запустить тесты (требует настройки)
npm test
```

## 📝 Добавление логирования

### Backend

```python
import logging
logger = logging.getLogger(__name__)

logger.info("ℹ️ Информационное сообщение")
logger.warning("⚠️ Предупреждение")
logger.error("❌ Ошибка")
```

### Frontend

```typescript
// Использовать console с префиксом
console.log('📄 Upload started:', jobId);
console.error('❌ Upload failed:', error);
```

## 🔐 Security Considerations

1. **File Validation**
   - Проверяйте расширения файлов
   - Ограничивайте размер файлов
   - Проверяйте MIME типы

2. **Input Sanitization**
   - Валидируйте ID задач
   - Используйте Pydantic для валидации
   - Экранируйте пользовательский ввод

3. **Error Handling**
   - Не передавайте детали ошибок клиенту
   - Логируйте полные ошибки на сервере
   - Возвращайте общие сообщения пользователю

## 📊 Performance Tips

### Backend
```python
# Используйте asyncio для IO операций
async def process():
    await DoclingService.process_document(...)

# Кэшируйте результаты (если нужно)
@functools.lru_cache(maxsize=100)
def cached_function():
    pass
```

### Frontend
```typescript
// Используйте React.memo для оптимизации
const StatsCard = React.memo(({ data }) => {...});

// Используйте useCallback для стабильности функций
const handleClick = useCallback(() => {...}, []);

// Используйте React Query для кэширования
const { data, isFetching } = useQuery({
  queryKey: ['stats'],
  staleTime: 1000 * 60 * 5, // 5 minutes
});
```

## 🐛 Debugging

### Backend Debug

```python
# Использовать logger вместо print
logger.debug("Debug info", extra={"variable": variable})

# Использовать pdb для отладки
import pdb; pdb.set_trace()
```

### Frontend Debug

```typescript
// Chrome DevTools
// F12 → Sources → Set breakpoints
// Console → See logs and errors

// React DevTools extension
// Inspect component state and props

// Network tab
// Проверьте API запросы и ответы
```

## 📦 Dependency Management

### Backend

```bash
# Добавить новую зависимость
pip install package-name
pip freeze > requirements.txt

# Обновить зависимости
pip install --upgrade pip
pip install -r requirements.txt --upgrade
```

### Frontend

```bash
# Добавить новую зависимость
npm install package-name

# Обновить зависимости
npm update

# Проверить устаревшие пакеты
npm outdated
```

## 🔄 CI/CD Preparation

### GitHub Actions Example

```yaml
name: Tests and Build

on: [push, pull_request]

jobs:
  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      - name: Run tests
        run: |
          cd backend
          pytest tests/

  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Node.js
        uses: actions/setup-node@v2
        with:
          node-version: '18'
      - name: Install dependencies
        run: |
          cd frontend
          npm install
      - name: Build
        run: |
          cd frontend
          npm run build
      - name: Lint
        run: |
          cd frontend
          npm run lint
```

## 📚 Полезные ссылки

- **Docling**: https://ds4sd.github.io/docling/
- **FastAPI**: https://fastapi.tiangolo.com/
- **React**: https://react.dev/
- **Ant Design**: https://ant.design/
- **React Query**: https://tanstack.com/query/
- **TypeScript**: https://www.typescriptlang.org/

## 💡 Best Practices

1. **Code Style**
   - Используйте type hints в Python
   - Используйте TypeScript strict mode
   - Следуйте PEP 8 для Python
   - Следуйте ESLint правилам

2. **Git Workflow**
   - Создавайте feature branches
   - Пишите descriptive commit messages
   - Делайте code reviews перед merge

3. **Documentation**
   - Документируйте сложные функции
   - Обновляйте README при изменениях
   - Пишите комментарии для неочевидного кода

4. **Testing**
   - Пишите unit тесты для бизнес-логики
   - Тестируйте edge cases
   - Используйте тестовые данные

## 🎯 Next Steps

- [ ] Добавить unit тесты
- [ ] Добавить database (сейчас in-memory storage)
- [ ] Добавить authentication/authorization
- [ ] Добавить rate limiting
- [ ] Добавить batch processing
- [ ] Добавить webhook notifications
- [ ] Добавить больше export форматов (JSON, XML)
- [ ] Добавить web worker для фронтенда
- [ ] Оптимизировать обработку больших файлов

---

**Happy coding! 🚀**

