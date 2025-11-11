# 🚀 Manual Startup Guide

Если автоматические скрипты не работают, используйте этот способ.

---

## ✅ Способ 1: Рекомендуемый (Два Терминала)

Самый надежный способ - запустить backend и frontend в отдельных терминалах.

### Терминал 1 - Backend

```powershell
# 1. Перейти в папку backend
cd backend

# 2. Создать виртуальное окружение (если его нет)
python -m venv venv

# 3. Активировать virutal environment
venv\Scripts\activate

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Запустить backend
python -m app.main
```

**Результат:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

### Терминал 2 - Frontend

```powershell
# 1. Перейти в папку frontend
cd frontend

# 2. Установить npm зависимости (если их нет)
npm install --legacy-peer-deps

# 3. Запустить frontend
npm run dev
```

**Результат:**
```
  ➜  Local:   http://localhost:5200/
```

---

## ✅ Способ 2: Один Терминал + Фоновый Процесс

Если хотите использовать один терминал:

```powershell
# 1. Установить backend
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 2. Запустить backend в фоне
start /B venv\Scripts\python.exe -m app.main

# 3. Ждать немного
timeout /t 3

# 4. Перейти в frontend
cd ..\frontend
npm install --legacy-peer-deps

# 5. Запустить frontend (будут видны логи frontend)
npm run dev
```

---

## ✅ Способ 3: Использовать Готовые Скрипты

### Если вы в PowerShell:
```powershell
# Более простой скрипт
.\run.bat

# Или оригинальный
.\start-dev.bat
```

### Если скрипты не работают:
```powershell
# Может потребоваться разрешить выполнение скриптов
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Потом запустить
.\run.bat
```

---

## 🐛 Если Ошибка "ModuleNotFoundError: No module named 'fastapi'"

Это означает что requirements.txt не установлены. Исправьте:

```powershell
cd backend

# Проверьте что venv активирована
venv\Scripts\activate

# Заново установите все пакеты
pip install -r requirements.txt

# Попробуйте запустить
python -m app.main
```

Если ошибка повторяется:
```powershell
# Создайте venv заново
rmdir /s venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

---

## 🐛 Если Ошибка "npm not found"

Node.js не установлен. Установите с https://nodejs.org/

```powershell
# Проверьте что npm установлен
npm --version

# Должен вывести версию, например: 10.2.0
```

---

## 🐛 Если Ошибка "python not found"

Python не установлен или не в PATH. Установите с https://www.python.org/

```powershell
# Проверьте что python установлен
python --version

# Если не работает, попробуйте
python3 --version
```

Если только `python3` работает, используйте его вместо `python`:
```powershell
cd backend
python3 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python3 -m app.main
```

---

## ✅ Проверка что всё работает

Когда оба сервера запущены, откройте:

1. **Frontend**: http://localhost:5200
   - Должна быть главная страница с Upload зоной

2. **API Docs**: http://localhost:8000/docs
   - Должна быть Swagger документация

3. **Backend Health**: http://localhost:8000/health
   - Должен вывести: `{"status":"ok","message":"..."}`

---

## 🎯 Рекомендуемая Последовательность

### Первый Раз:
1. Запустить backend (Способ 1, Терминал 1)
2. Когда стартовал, запустить frontend (Способ 1, Терминал 2)
3. Открыть http://localhost:5200

### Следующие Разы:
1. Простой скрипт: `.\run.bat`
2. Или Способ 1 с двумя терминалами

---

## 📋 Быстрая Справка

```powershell
# Переместиться в backend
cd backend

# Активировать виртуальное окружение
venv\Scripts\activate

# Деактивировать виртуальное окружение
deactivate

# Установить Python пакеты
pip install -r requirements.txt

# Запустить backend
python -m app.main

# Переместиться в frontend
cd ../frontend

# Установить npm пакеты
npm install

# Запустить frontend
npm run dev

# Остановить сервер (в терминале)
Ctrl+C
```

---

## 🎉 Готово!

Если всё работает, вы должны увидеть:
- ✅ Backend на http://localhost:8000
- ✅ Frontend на http://localhost:5200
- ✅ Никаких ошибок в консоли

**Удачи!** 🚀

