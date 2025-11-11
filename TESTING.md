# 🧪 Testing Guide

Полное руководство по тестированию Docling Document Processor.

## 🎯 Типы Тестов

```
┌──────────────────────────────────────────────────────────┐
│                    Testing Pyramid                       │
│                                                          │
│                      ▲ End-to-End                        │
│                     ╱│╲                                  │
│                    ╱ │ ╲                                 │
│                   ╱  │  ╲ Integration Tests              │
│                  ╱   │   ╲                               │
│                 ╱    │    ╲                              │
│                ╱_____│_____╲ Unit Tests                  │
│               ╱      │      ╲                            │
│              ╱       │       ╲                           │
│                                                          │
│  Many fast tests  →  Few slow tests                     │
│  Cheap to fix     →  Expensive to fix                   │
└──────────────────────────────────────────────────────────┘
```

## 🔧 Backend Testing

### Setup

```bash
cd backend

# Установить тестовые зависимости
pip install pytest pytest-asyncio pytest-cov

# Создать папку для тестов
mkdir tests
touch tests/__init__.py
```

### Unit Tests - Docling Service

```python
# tests/test_docling_service.py
import pytest
import tempfile
from pathlib import Path
from app.services.docling_service import DoclingService

@pytest.mark.asyncio
async def test_get_converter():
    """Test DocumentConverter initialization."""
    converter = await DoclingService.get_converter()
    assert converter is not None
    
    # Test that same instance is returned (singleton)
    converter2 = await DoclingService.get_converter()
    assert converter is converter2

@pytest.mark.asyncio
async def test_process_document_with_sample_pdf():
    """Test document processing with sample PDF."""
    # Create temporary test file
    with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as f:
        # Write minimal PDF
        f.write(b'%PDF-1.4...')  # Minimal PDF header
        temp_path = Path(f.name)
    
    try:
        # This would fail with invalid PDF, but tests the structure
        doc, processing_time = await DoclingService.process_document(
            file_path=temp_path,
            file_format='PDF',
            job_id='test_job_1',
        )
        
        assert doc is not None
        assert processing_time > 0
        assert isinstance(processing_time, float)
    finally:
        temp_path.unlink()

@pytest.mark.asyncio
async def test_extract_tables():
    """Test table extraction."""
    from unittest.mock import Mock
    
    # Mock DoclingDocument with table
    mock_doc = Mock()
    mock_doc.export_to_iterable.return_value = []
    
    tables = await DoclingService.extract_tables(mock_doc, 'test_job_1')
    
    assert isinstance(tables, list)
    assert len(tables) == 0  # No tables in mock
```

### Unit Tests - Export Service

```python
# tests/test_export_service.py
import pytest
from app.services.export_service import ExportService

def test_determine_export_format_pdf():
    """Test export format for PDF."""
    format = ExportService.determine_export_format('PDF')
    assert format == 'xlsx'

def test_determine_export_format_docx():
    """Test export format for DOCX."""
    format = ExportService.determine_export_format('DOCX')
    assert format == 'md'

def test_determine_export_format_image():
    """Test export format for images."""
    for ext in ['PNG', 'JPG', 'JPEG']:
        format = ExportService.determine_export_format(ext)
        assert format == 'md'

def test_get_result_filename_pdf():
    """Test result filename generation for PDF."""
    filename = ExportService.get_result_filename(
        'document.pdf',
        'xlsx'
    )
    assert filename == 'document_result.xlsx'

def test_get_result_filename_docx():
    """Test result filename generation for DOCX."""
    filename = ExportService.get_result_filename(
        'report.docx',
        'md'
    )
    assert filename == 'report_result.md'
```

### Unit Tests - Job Manager

```python
# tests/test_job_manager.py
import pytest
import asyncio
from app.services.job_manager import JobManager
from app.utils.constants import ProcessingStatus

@pytest.mark.asyncio
async def test_create_job():
    """Test job creation."""
    await JobManager.create_job(
        job_id='test_1',
        file_path='/tmp/test.pdf',
        file_name='test.pdf',
        file_format='PDF',
        enable_vlm=False,
    )
    
    job = await JobManager.get_job_status('test_1')
    assert job is not None
    assert job['status'] == ProcessingStatus.PENDING
    assert job['progress'] == 0

@pytest.mark.asyncio
async def test_update_job_status():
    """Test job status update."""
    await JobManager.create_job(
        job_id='test_2',
        file_path='/tmp/test.pdf',
        file_name='test.pdf',
        file_format='PDF',
    )
    
    await JobManager.update_job_status(
        'test_2',
        ProcessingStatus.PROCESSING,
        progress=50,
    )
    
    job = await JobManager.get_job_status('test_2')
    assert job['status'] == ProcessingStatus.PROCESSING
    assert job['progress'] == 50

@pytest.mark.asyncio
async def test_get_all_stats():
    """Test statistics calculation."""
    # Create some test jobs
    for i in range(3):
        await JobManager.create_job(
            job_id=f'test_{i}',
            file_path=f'/tmp/test_{i}.pdf',
            file_name=f'test_{i}.pdf',
            file_format='PDF',
        )
    
    stats = await JobManager.get_all_stats()
    
    assert stats['total_processed'] >= 3
    assert stats['total_succeeded'] >= 0
    assert stats['success_rate'] >= 0
```

### Запуск Backend Тестов

```bash
# Запустить все тесты
pytest tests/ -v

# Запустить определенный файл
pytest tests/test_export_service.py -v

# Запустить определенный тест
pytest tests/test_export_service.py::test_determine_export_format_pdf -v

# С покрытием кода
pytest tests/ --cov=app --cov-report=html

# В режиме watch (требует pytest-watch)
ptw tests/
```

## 🎨 Frontend Testing

### Setup

```bash
cd frontend

# Установить тестовые зависимости (требует конфигурации)
npm install --save-dev vitest @testing-library/react @testing-library/jest-dom

# Создать папку для тестов
mkdir -p src/__tests__
```

### Component Tests

```typescript
// src/__tests__/App.test.tsx
import { render, screen } from '@testing-library/react';
import { QueryClientProvider } from '@tanstack/react-query';
import { queryClient } from '@/shared/api/client';
import App from '../App';

describe('App Component', () => {
  it('renders header', () => {
    render(
      <QueryClientProvider client={queryClient}>
        <App />
      </QueryClientProvider>
    );
    
    expect(screen.getByText('Docling Document Processor')).toBeInTheDocument();
  });

  it('renders upload widget', () => {
    render(
      <QueryClientProvider client={queryClient}>
        <App />
      </QueryClientProvider>
    );
    
    expect(screen.getByText('📄 Upload Document')).toBeInTheDocument();
  });

  it('renders stats widget', () => {
    render(
      <QueryClientProvider client={queryClient}>
        <App />
      </QueryClientProvider>
    );
    
    expect(screen.getByText('📊 Statistics')).toBeInTheDocument();
  });
});
```

### API Tests

```typescript
// src/__tests__/documentApi.test.ts
import { documentApi } from '@/shared/api/document-api';

describe('documentApi', () => {
  it('should have uploadDocument method', () => {
    expect(documentApi.uploadDocument).toBeDefined();
  });

  it('should have getStatus method', () => {
    expect(documentApi.getStatus).toBeDefined();
  });

  it('should have downloadResult method', () => {
    expect(documentApi.downloadResult).toBeDefined();
  });

  it('should have getStats method', () => {
    expect(documentApi.getStats).toBeDefined();
  });
});
```

### Запуск Frontend Тестов

```bash
# Запустить все тесты
npm test

# Запустить в режиме watch
npm test -- --watch

# С покрытием кода
npm test -- --coverage
```

## 🔄 Integration Tests

### Backend API Integration

```python
# tests/test_api_integration.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """Test health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_get_formats():
    """Test supported formats endpoint."""
    response = client.get("/api/formats")
    assert response.status_code == 200
    
    data = response.json()
    assert "supported" in data
    assert "PDF" in data["supported"]
    assert "max_file_size" in data

def test_upload_without_file():
    """Test upload endpoint error handling."""
    response = client.post("/api/upload")
    assert response.status_code == 422  # Validation error

def test_status_nonexistent_job():
    """Test getting status of non-existent job."""
    response = client.get("/api/status/nonexistent_job_id")
    assert response.status_code == 404
```

## 📊 E2E Tests (Manual)

### Checklist для ручного тестирования

```
UPLOAD FLOW
☐ Загрузить файл через drag & drop
☐ Загрузить файл через клик
☐ Отметить VLM опцию
☐ Загрузить с VLM
☐ Попытаться загрузить недопустимый формат (должна ошибка)
☐ Попытаться загрузить файл > 100MB (должна ошибка)

PROCESSING FLOW
☐ Видна полоса прогресса (10% → 100%)
☐ Статус обновляется в реальном времени
☐ Время обработки корректно вычисляется
☐ При ошибке показано сообщение об ошибке

DOWNLOAD FLOW
☐ Кнопка "Скачать результат" активна после завершения
☐ PDF → XLSX скачивается корректно
☐ DOCX → MD скачивается корректно
☐ Результат имеет правильное имя файла

STATS FLOW
☐ Статистика обновляется после обработки
☐ Процент успеха вычисляется правильно
☐ Статистика по форматам показывает правильные числа

UI/UX
☐ Адаптивный дизайн (мобильный, планшет, десктоп)
☐ Все кнопки работают
☐ Форма сбрасывается после загрузки
☐ Нет конфликтов стилей
☐ Все тексты видны и читаемы
```

### Test Cases для разных документов

```
PDF DOCUMENTS
  ☐ Простой PDF с текстом
  ☐ PDF с таблицами
  ☐ PDF со сложными таблицами
  ☐ Сканированный PDF (требует OCR)
  ☐ PDF с изображениями
  ☐ Многостраничный PDF

OFFICE DOCUMENTS
  ☐ DOCX с простым текстом
  ☐ DOCX с таблицами
  ☐ XLSX таблица
  ☐ PPTX презентация

IMAGES
  ☐ PNG со сканом документа
  ☐ JPG качественный
  ☐ JPG низкое качество
  ☐ TIFF с текстом

EDGE CASES
  ☐ Очень маленький файл (1KB)
  ☐ Большой файл (50MB)
  ☐ Файл с русским названием
  ☐ Файл с спецсимволами в названии
  ☐ Файл без расширения
  ☐ Файл с неправильным расширением
```

## 🔍 Performance Tests

### Backend Performance

```bash
# Установить инструменты
pip install locust

# Создать test_performance.py
# (код ниже)

# Запустить load test
locust -f tests/test_performance.py
```

```python
# tests/test_performance.py
from locust import HttpUser, task, between

class DoclingUser(HttpUser):
    wait_time = between(1, 2)
    
    @task
    def health_check(self):
        self.client.get("/health")
    
    @task
    def get_formats(self):
        self.client.get("/api/formats")
    
    @task
    def get_stats(self):
        self.client.get("/api/stats")
```

### Frontend Performance

```bash
# Lighthouse в Chrome DevTools
1. F12 → Lighthouse
2. Generate report
3. Проверить Performance, Accessibility, Best Practices

# WebPageTest
https://www.webpagetest.org/
```

## 🐛 Debugging Tests

### Backend Debug

```bash
# Запустить с verbose output
pytest tests/ -v -s

# Запустить с debugger
pytest tests/ --pdb

# Запустить определенный тест с prints
pytest tests/test_file.py::test_function -s
```

### Frontend Debug

```bash
# Debug с VS Code
# .vscode/launch.json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "chrome",
      "request": "launch",
      "name": "Launch Chrome",
      "url": "http://localhost:5173",
      "webRoot": "${workspaceFolder}/frontend"
    }
  ]
}
```

## 📝 Покрытие Кода

### Backend Coverage

```bash
# Сгенерировать отчет о покрытии
pytest tests/ --cov=app --cov-report=html

# Открыть отчет
open htmlcov/index.html

# Целевое покрытие: 80%+
```

### Frontend Coverage

```bash
# С настройкой vitest
npm test -- --coverage

# Целевое покрытие: 70%+
```

## ✅ Pre-commit Checks

### Git Hooks

```bash
# Создать pre-commit hook
# .git/hooks/pre-commit
#!/bin/bash
cd backend && pytest tests/ -q || exit 1
cd ../frontend && npm test -- --bail || exit 1
```

## 📚 Полезные Ресурсы

- **pytest**: https://docs.pytest.org/
- **Testing Library**: https://testing-library.com/
- **FastAPI Testing**: https://fastapi.tiangolo.com/tutorial/testing/
- **Vitest**: https://vitest.dev/
- **Locust**: https://locust.io/

## 🎯 Best Practices

1. **Пишите тесты перед кодом** (TDD)
2. **Один assert на тест** (или логически связанные)
3. **Используйте descriptive names** для тестов
4. **Isolate tests** - не зависят друг от друга
5. **Mock external services** в unit тестах
6. **Test happy path и error cases**
7. **Поддерживайте тесты в актуальности**

---

**Happy testing! 🚀**

