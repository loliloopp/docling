# 🔧 Port Configuration Update

**Дата**: 7 ноября 2025  
**Изменение**: Порт фронтенда изменен с 3000 на 5200

---

## ✅ Что было изменено

### 1. Frontend Configuration
- **vite.config.ts**: Порт изменен с 3000 на 5200
- Добавлен `host: 'localhost'` для явного указания хоста

### 2. Backend Configuration  
- **backend/app/config.py**: Добавлены новые CORS origins
  - http://localhost:5200
  - http://127.0.0.1:5200

### 3. Documentation Updates
- **README.md**: Обновлены ссылки на порт
- **QUICKSTART.md**: Обновлены порты везде
- **SETUP.md**: Обновлены все ссылки на localhost:5173 → localhost:5200
- **ИНСТРУКЦИЯ.md**: Обновлены русские инструкции
- **ARCHITECTURE.md**: Портолиалась ссылка

---

## 🚀 Новые Адреса

| Сервис | Старый Порт | Новый Порт | Адрес |
|--------|-----------|-----------|-------|
| Frontend | 3000 | 5200 | http://localhost:5200 |
| Backend | - | 8000 | http://localhost:8000 |
| API Docs | - | 8000 | http://localhost:8000/docs |

---

## 📝 Как Запустить Теперь

### Windows
```powershell
.\start-dev.bat
# Откроет:
# - Frontend: http://localhost:5200
# - Backend: http://localhost:8000
```

### Linux/Mac
```bash
./start-dev.sh
# Откроет:
# - Frontend: http://localhost:5200
# - Backend: http://localhost:8000
```

### Или вручную
```bash
# Backend
cd backend
python -m app.main  # Запуск на 8000

# Frontend (в новом терминале)
cd frontend
npm run dev  # Запуск на 5200
```

---

## ✨ Преимущества

✅ Избегаем конфликта с портом 3000 (часто занят)  
✅ Порт 5200 более свободен  
✅ Ближе к стандартному диапазону dev портов  
✅ Легко запомнить (5200 = 5 + 200 = 5000 + 200)  

---

## 🐛 Если Что-то Не Работает

### Frontend по-прежнему запускается на 3000
```bash
# Очистить кэш
rm -rf node_modules package-lock.json
npm install

# И запустить снова
npm run dev
```

### CORS ошибка
```
✅ Уже исправлено в backend/app/config.py
✅ Порт 5200 добавлен в CORS_ORIGINS
```

### Порт 5200 занят
```bash
# Используйте другой порт через переменную окружения
npm run dev -- --port 5300
```

---

## 📋 Файлы которые были изменены

1. ✅ `frontend/vite.config.ts` - порт 5200
2. ✅ `backend/app/config.py` - добавлен CORS для 5200
3. ✅ `README.md` - обновлены ссылки
4. ✅ `QUICKSTART.md` - обновлены ссылки
5. ✅ `SETUP.md` - обновлены все ссылки
6. ✅ `ИНСТРУКЦИЯ.md` - обновлены ссылки

---

## 🎯 Всё Готово!

Теперь фронтенд запустится на **http://localhost:5200** 🎉

**Команда для запуска:**
```bash
.\start-dev.bat  # Windows
./start-dev.sh   # Linux/Mac
```

**Открыть:** http://localhost:5200

