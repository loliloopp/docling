# 🔧 Quick Fix - npm package.json not found

**Проблема**: npm не может найти package.json в корневой папке

**Решение**: Frontend находится в подпапке `frontend/`

---

## ✅ Быстрое Решение

### Шаг 1: Перейти в папку frontend
```powershell
cd frontend
```

### Шаг 2: Установить зависимости
```powershell
npm install --legacy-peer-deps
```

### Шаг 3: Запустить фронтенд
```powershell
npm run dev
```

**Результат**: Frontend запустится на http://localhost:5200 ✅

---

## 📋 Альтернативный Способ - Использовать Скрипты

Если хотите запустить оба сервера (backend + frontend) одновременно:

### Windows
```powershell
.\start-dev.bat
```

Это автоматически:
1. ✅ Установит зависимости frontend (если нужно)
2. ✅ Запустит backend на 8000
3. ✅ Запустит frontend на 5200

### Linux/Mac
```bash
chmod +x start-dev.sh
./start-dev.sh
```

---

## 🎯 Полные Команды

### Только Backend
```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

### Только Frontend
```powershell
cd frontend
npm install --legacy-peer-deps
npm run dev
```

### Оба Сервера
```powershell
# Способ 1: Используя скрипт
.\start-dev.bat

# Способ 2: В двух терминалах

# Терминал 1 (Backend)
cd backend
python -m venv venv
venv\Scripts\activate
python -m app.main

# Терминал 2 (Frontend)
cd frontend
npm install --legacy-peer-deps
npm run dev
```

---

## 🌐 Адреса После Запуска

- **Frontend**: http://localhost:5200
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## ✨ После Первого Запуска

Когда установили зависимости, в следующий раз можно просто:

```powershell
cd frontend
npm run dev
```

Без переустановки npm пакетов! 🚀

---

**Готово!** Теперь фронтенд будет работать корректно! 🎉

