# Docling Document Processor - Setup Guide 📋

Полное руководство по установке и запуску проекта.

## 📦 Требования

- **Python**: 3.10 или выше
- **Node.js**: 18 или выше
- **npm**: 9 или выше
- **RAM**: 4 GB минимум
- **Дисковое пространство**: 5 GB (для моделей Docling)

## 🖥️ Проверка требований

### Проверить Python
```bash
python --version
# Должен быть Python 3.10+
```

### Проверить Node.js
```bash
node --version
npm --version
# Должны быть Node 18+ и npm 9+
```

## 🚀 Установка на Windows

### 1. Клонировать репозиторий (если еще не клонировали)
```bash
git clone https://github.com/docling-project/docling
cd docling-processor
```

### 2. Установить зависимости
```bash
# Быстрый способ с Make
make install

# ИЛИ вручную:

# Backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
cd ..

# Frontend
cd frontend
npm install
cd ..
```

### 3. Запустить приложение
```bash
# Способ 1: Использовать batch скрипт
start-dev.bat

# Способ 2: Использовать Make
make dev

# Способ 3: Запустить серверы отдельно
# Открыть два терминала

# Терминал 1 - Backend
cd backend
venv\Scripts\activate
python -m app.main

# Терминал 2 - Frontend
cd frontend
npm run dev
```

### 4. Открыть приложение
- **Фронтенд**: http://localhost:5200
- **API**: http://localhost:8000/docs
- **API Swagger**: http://localhost:8000/docs

## 🖥️ Установка на macOS/Linux

### 1. Клонировать репозиторий
```bash
git clone https://github.com/docling-project/docling
cd docling-processor
```

### 2. Установить зависимости
```bash
# Быстрый способ с Make
make install

# ИЛИ вручную:

# Backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ..

# Frontend
cd frontend
npm install
cd ..
```

### 3. Запустить приложение
```bash
# Способ 1: Использовать shell скрипт
chmod +x start-dev.sh
./start-dev.sh

# Способ 2: Использовать Make
make dev

# Способ 3: Запустить серверы отдельно
# Открыть два терминала

# Терминал 1 - Backend
cd backend
source venv/bin/activate
python -m app.main

# Терминал 2 - Frontend
cd frontend
npm run dev
```

### 4. Открыть приложение
- **Фронтенд**: http://localhost:5200
- **API**: http://localhost:8000/docs

## 🐳 Установка с Docker

### 1. Собрать образ
```bash
docker build -t docling-processor:latest .
```

### 2. Запустить контейнер
```bash
docker run -p 8000:8000 \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/results:/app/results \
  -v $(pwd)/logs:/app/logs \
  docling-processor:latest
```

### 3. Открыть приложение
- **API**: http://localhost:8000/docs
- **Swagger**: http://localhost:8000/docs

## 🔧 Конфигурация

### Backend Configuration

Создать файл `backend/.env`:
```env
# Server
HOST=0.0.0.0
PORT=8000
DEBUG=true

# OCR и Docling
ENABLE_OCR=true
DOCLING_LAYOUT_MODEL=heron

# File size limit (in bytes, default: 100MB)
MAX_FILE_SIZE=104857600

# VLM API (если нужно)
VLM_API_URL=http://localhost:8001
```

### Frontend Configuration

Создать файл `frontend/.env.local`:
```env
VITE_API_URL=http://localhost:8000
```

## 📁 Структура папок

После запуска приложение создаст следующие папки:

```
docling-processor/
├── uploads/          # Загруженные файлы
├── results/          # Результаты обработки
└── logs/             # Логи приложения
```

## ✅ Проверка установки

### Проверить Backend
```bash
# Должен вернуть OK
curl http://localhost:8000/health

# Получить документацию API
curl http://localhost:8000/docs
```

### Проверить Frontend
Открыть в браузере: http://localhost:5200

## 🐛 Troubleshooting

### Python: Command not found
```bash
# Попробовать python3 вместо python
python3 --version

# Или добавить python в PATH (Windows)
```

### Virtual environment issues
```bash
# Удалить старую venv и создать новую
cd backend
rm -rf venv
python -m venv venv
```

### npm: Permission denied
```bash
# На Linux/Mac, может потребоваться sudo
sudo npm install -g npm@latest
```

### Backend port 8000 уже занят
```bash
# Изменить PORT в backend/.env
PORT=8001

# Обновить VITE_API_URL в frontend/.env.local
VITE_API_URL=http://localhost:8001
```

### Frontend port 5173 уже занят
```bash
# Frontend автоматически использует следующий свободный порт
# Или явно указать порт
npm run dev -- --port 5174
```

### CORS ошибки
Backend уже настроен для CORS:
- http://localhost:3000
- http://localhost:5200
- http://127.0.0.1:3000
- http://127.0.0.1:5173

Если нужен другой origin, отредактировать `backend/app/config.py`.

### Out of Memory ошибки
Docling может требовать много памяти при обработке больших PDF.
```bash
# Увеличить лимит памяти для Python (если возможно)
# Или обработать меньшие файлы
```

## 📚 Дополнительные ресурсы

- **Docling Documentation**: https://ds4sd.github.io/docling/
- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **React Documentation**: https://react.dev/
- **Ant Design Documentation**: https://ant.design/

## 🎯 Что дальше?

1. **Прочитать** README.md для полного описания
2. **Изучить** API документацию на http://localhost:8000/docs
3. **Загрузить** тестовый документ для проверки
4. **Изучить** код в `backend/app/` и `frontend/src/`

## 💡 Советы

### Для разработки
```bash
# Backend с автоперезагрузкой
make backend

# Frontend с горячей перезагрузкой
make frontend

# Оба сервера одновременно
make dev
```

### Для очистки
```bash
# Удалить все загруженные файлы и результаты
make clean

# Удалить только временные файлы
rm -rf backend/uploads backend/results
```

### Для форматирования кода
```bash
# Скоро будет добавлено
```

## 🔐 Безопасность

- Все файлы хранятся локально
- Нет передачи данных на внешние серверы
- Автоматическая очистка старых файлов
- Ограничение размера файлов

## 📞 Получить помощь

1. Проверить логи: `logs/app.log`
2. Открыть issue на GitHub
3. Проверить документацию Docling

---

**Happy documenting! 🎉**

