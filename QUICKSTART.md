# 🚀 Quick Start - Docling Document Processor

Запустить проект за 5 минут!

## ⚡ Самый быстрый способ (Windows)

### 1. Откройте PowerShell в папке проекта
```powershell
# Перейти в папку проекта
cd C:\Users\postoev.e.v\CursorProjects\docling-processor
```

### 2. Запустите скрипт
```powershell
.\start-dev.bat
```

**Готово!** Два окна откроются автоматически:
- **Backend**: http://localhost:8000 (будет работать в фоне)
- **Frontend**: http://localhost:5200 (откроется браузер)

## ⚡ Самый быстрый способ (macOS/Linux)

### 1. Откройте терминал в папке проекта
```bash
cd docling-processor
```

### 2. Запустите скрипт
```bash
chmod +x start-dev.sh
./start-dev.sh
```

**Готово!** Оба сервера запустятся:
- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:5200

## 📱 Использование

### 1. Загрузить документ
1. Откройте http://localhost:5200 в браузере
2. Перетащите документ в зону загрузки **ИЛИ** нажмите для выбора
3. Опционально: отметьте "Использовать VLM для дополнительного анализа"
4. Нажмите "Upload"

### 2. Отследить обработку
- Статус обновляется в реальном времени
- Видна полоса прогресса (10% → 100%)
- Показываются временные метки

### 3. Скачать результат
Когда готово, нажмите "Скачать результат":
- **Если PDF**: Скачивается файл `.xlsx` с таблицами
- **Если другой формат**: Скачивается файл `.md` для RAG-систем

### 4. Смотреть статистику
На правой панели видна актуальная статистика:
- Всего обработано документов
- Успешных / Ошибок
- Среднее время обработки
- Процент успеха

## 📁 Поддерживаемые форматы

✅ **Документы**: PDF, DOCX, XLSX, PPTX
✅ **Изображения**: PNG, JPG, JPEG, TIFF

## ⚙️ Конфигурация (опционально)

Если нужно изменить порты или другие настройки:

### Backend - `backend/.env`
```env
PORT=8000        # Порт API
DEBUG=true       # Режим разработки
ENABLE_OCR=true  # Распознавание текста
```

### Frontend - `frontend/.env.local`
```env
VITE_API_URL=http://localhost:8000
```

## 🧹 Очистка и перезагрузка

### Удалить загруженные файлы
```bash
rm -rf uploads results logs
```

### Переустановить зависимости
```bash
# Backend
cd backend
rm -rf venv
python -m venv venv
venv\Scripts\activate  # Windows: venv/bin/activate на Linux
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules
npm install
```

## 🛑 Остановить серверы

### Windows
Просто закройте оба окна командной строки

### macOS/Linux
```bash
Ctrl+C
```

## 📊 API Documentation

Открыть интерактивную документацию:
```
http://localhost:8000/docs
```

## 🐛 Проблемы?

### ❌ "Port already in use"
```bash
# Windows: найти процесс на порту 8000
netstat -ano | findstr :8000

# Или просто изменить порт в backend/.env
PORT=8001
```

### ❌ "python not found"
```bash
# Используйте python3
python3 -m venv venv
```

### ❌ "npm not found"
```bash
# Установить Node.js с https://nodejs.org/
```

## 📚 Дополнительно

- **Полная документация**: [README.md](README.md)
- **Детальная инструкция**: [SETUP.md](SETUP.md)
- **Docling docs**: https://ds4sd.github.io/docling/

## ✨ Готово!

Теперь у вас есть полностью рабочее приложение для обработки документов! 🎉

**Попробуйте**:
1. Загрузить PDF → получите XLSX с таблицами
2. Загрузить DOCX → получите Markdown
3. Загрузить изображение → OCR распознает текст

---

**Need help?** Проверьте полное руководство [SETUP.md](SETUP.md)

