# 🤝 Contributing Guide

Спасибо за интерес к проекту! Вот как вы можете помочь.

## 📋 Код Поведения

Мы приверженцы открытого, дружелюбного сообщества. Пожалуйста:
- Будьте уважительны к другим
- Фокусируйтесь на коде, а не на авторе
- Помогайте новичкам
- Пресекайте дискриминацию

## 🐛 Найти Баг?

### 1. Проверьте Issues
Сначала проверьте, не был ли уже сообщен баг в [Issues](https://github.com/docling-project/docling/issues).

### 2. Создайте Issue с информацией:
```markdown
**Описание**
Краткое описание бага

**Как воспроизвести**
1. Шаг 1
2. Шаг 2
3. Видите ошибку

**Ожидаемое поведение**
Что должно было произойти

**Актуальное поведение**
Что произошло на самом деле

**Окружение**
- OS: Windows/macOS/Linux
- Python: 3.10/3.11/3.12
- Node: 18/20
- Browser: Chrome/Firefox

**Дополнительный контекст**
Логи, скриншоты, и т.д.
```

## 💡 Предложить Feature?

### 1. Откройте Discussion
Сначала обсудите идею в Issues.

### 2. Опишите Feature:
```markdown
**Описание**
Что нужно добавить и почему

**Использование**
Как пользователи будут это использовать

**Альтернативы**
Другие способы решить эту проблему

**Дополнительный контекст**
Ссылки, примеры, и т.д.
```

## 🔨 Как Контрибьютить Код

### 1. Fork Репозиторий
```bash
# Перейти на GitHub и нажать "Fork"
```

### 2. Клонировать Fork
```bash
git clone https://github.com/YOUR_USERNAME/docling-processor.git
cd docling-processor
```

### 3. Создать Feature Branch
```bash
# Из main ветки
git checkout main
git pull origin main

# Создать feature branch
git checkout -b feature/your-feature-name
```

### 4. Сделать Изменения
```bash
# Установить зависимости
make install

# Запустить dev окружение
make dev

# Сделать изменения
# ...
```

### 5. Commit Изменения
```bash
# Соблюдайте conventional commits
git add .

# Хорошие commit сообщения:
git commit -m "feat: add JSON export format"
git commit -m "fix: resolve CORS issue in production"
git commit -m "docs: update README with new features"
git commit -m "refactor: simplify document processing logic"
git commit -m "test: add unit tests for export service"

# Не хорошие:
git commit -m "fixes"
git commit -m "wip"
git commit -m "update"
```

### 6. Push в Fork
```bash
git push origin feature/your-feature-name
```

### 7. Создать Pull Request
1. Перейти на GitHub
2. Нажать "New Pull Request"
3. Выбрать ваш branch
4. Написать описание PR

### PR Шаблон:
```markdown
## Описание
Краткое описание изменений

## Тип Изменений
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Refactoring

## Связанные Issues
Fixes #123

## Изменения
- Добавлено X
- Удалено Y
- Изменено Z

## Тестирование
Как вы это тестировали?

## Checklist
- [ ] Код следует стилю проекта
- [ ] Сделаны self-review изменений
- [ ] Добавлены/обновлены комментарии
- [ ] Обновлена документация
- [ ] Нет новых warnings
- [ ] Добавлены тесты (если нужно)
- [ ] Все тесты проходят локально
```

## 📝 Стиль Кода

### Python
```python
# ✅ GOOD
def process_document(
    file_path: str,
    enable_ocr: bool = True,
) -> dict[str, Any]:
    """Process document using Docling.
    
    Args:
        file_path: Path to document
        enable_ocr: Enable OCR processing
        
    Returns:
        Processing result
    """
    logger.info(f"Processing: {file_path}")
    
    try:
        result = converter.convert(file_path)
        return {"success": True, "data": result}
    except Exception as e:
        logger.error(f"Processing failed: {e}")
        raise

# ❌ BAD
def process_doc(fp, ocr=True):
    # process the doc
    r = conv.convert(fp)
    return r
```

### TypeScript/React
```typescript
// ✅ GOOD
interface DocumentProps {
  jobId: string;
  onProcessing: (status: ProcessingStatus) => void;
}

const DocumentProcessor: React.FC<DocumentProps> = ({
  jobId,
  onProcessing,
}) => {
  const [status, setStatus] = React.useState<ProcessingStatus>('pending');

  React.useEffect(() => {
    const fetchStatus = async () => {
      try {
        const result = await documentApi.getStatus(jobId);
        setStatus(result.status);
        onProcessing(result.status);
      } catch (error) {
        logger.error('Failed to fetch status:', error);
      }
    };

    fetchStatus();
  }, [jobId, onProcessing]);

  return <div>{status}</div>;
};

// ❌ BAD
const DocProcessor = ({ id, onProc }) => {
  const [s, setS] = useState('pending');
  useEffect(() => {
    fetch(`/api/status/${id}`)
      .then(r => r.json())
      .then(d => {
        setS(d.status);
        onProc(d.status);
      });
  }, []);
  return <div>{s}</div>;
};
```

## 🧪 Тестирование

### Перед Push
```bash
# Backend тесты
cd backend
python -m pytest tests/ -v

# Frontend lint
cd frontend
npm run lint

# Frontend build
npm run build
```

### Добавить Тесты
```python
# backend/tests/test_export_service.py
import pytest
from app.services.export_service import ExportService

def test_determine_export_format_pdf():
    result = ExportService.determine_export_format("PDF")
    assert result == "xlsx"

def test_determine_export_format_docx():
    result = ExportService.determine_export_format("DOCX")
    assert result == "md"
```

## 📚 Документация

Обновляйте документацию вместе с кодом:

### Обновить README.md
Если добавляете новую функцию, обновите README.

### Обновить DEVELOPMENT.md
Документируйте архитектурные решения.

### Code Comments
```python
# Плохо
x = y + 1  # increment

# Хорошо
# Process timing offset (in seconds)
timing_offset = processing_time + 1
```

## 🔄 Review Process

1. **Author** создает PR
2. **Reviewers** проверяют код
3. **Author** исправляет замечания
4. **Maintainer** мержит PR

## ✅ Checklist перед PR

- [ ] Код работает локально
- [ ] Нет console.log/print в коде
- [ ] Добавлены type hints (Python) / types (TS)
- [ ] Нет TODO/FIXME комментариев (или в Issue)
- [ ] Обновлена документация
- [ ] Добавлены тесты
- [ ] Лог сообщение описывает изменение
- [ ] Не ломает существующий функционал

## 🐳 Docker Support

Если меняете requirements или конфигурацию:
```bash
# Пересобрать образ
docker build -t docling-processor:latest .

# Протестировать
docker run -p 8000:8000 docling-processor:latest
```

## 📞 Помощь

Если возникли вопросы:
1. Проверьте [Issues](https://github.com/docling-project/docling/issues)
2. Спросите в [Discussions](https://github.com/docling-project/docling/discussions)
3. Прочитайте [Documentation](https://ds4sd.github.io/docling/)

## 🎉 Спасибо!

Ваш вклад помогает сделать проект лучше!

---

**Давайте создавать вместе! 💪**

