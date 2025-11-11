# 🌐 Network Access Configuration

Настройка доступа к dev серверам с разных машин в сети.

---

## ✅ Что Было Настроено

### Frontend (Vite)
- **vite.config.ts**: Изменен `host` с `localhost` на `0.0.0.0`
  - ✅ Доступен на http://localhost:5200
  - ✅ Доступен на http://192.168.8.118:5200 (ваш IP адрес)
  - ✅ Доступен на любом IP адресе машины:5200

### Backend (FastAPI)
- **app/config.py**: Добавлены CORS origins для 192.168.8.118
  - ✅ Доступен на http://localhost:8000
  - ✅ Доступен на http://192.168.8.118:8000

---

## 🚀 Запуск Серверов

### Способ 1: Автоматический Запуск (Рекомендуется)

```powershell
.\start-dev.bat
```

Это запустит:
- Backend на http://localhost:8000 (и http://192.168.8.118:8000)
- Frontend на http://localhost:5200 (и http://192.168.8.118:5200)

### Способ 2: Ручной Запуск

**Terminal 1 - Backend:**
```powershell
cd backend
venv\Scripts\activate
python -m app.main

# Вывод:
# INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Terminal 2 - Frontend:**
```powershell
cd frontend
npm run dev

# Вывод:
# ➜  Local:   http://localhost:5200
# ➜  Network: http://192.168.8.118:5200
```

---

## 🌐 Доступные Адреса

| Сервис | Локальный | Network IP | Порт |
|--------|-----------|-----------|------|
| **Frontend** | http://localhost:5200 | http://192.168.8.118:5200 | 5200 |
| **Backend** | http://localhost:8000 | http://192.168.8.118:8000 | 8000 |
| **API Docs** | http://localhost:8000/docs | http://192.168.8.118:8000/docs | 8000 |

---

## 📱 Использование с Разных Машин

### Из Другой Машины в Сети

```
http://192.168.8.118:5200
```

Это даст доступ к:
- Frontend приложению
- API на http://192.168.8.118:8000/api

---

## ⚙️ Конфигурация в Коде

### frontend/vite.config.ts
```typescript
server: {
  port: 5200,
  host: '0.0.0.0',  // ✅ Слушает на всех интерфейсах
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true,
    },
  },
}
```

### backend/app/config.py
```python
CORS_ORIGINS: list[str] = [
  "http://localhost:5200",
  "http://127.0.0.1:5200",
  "http://192.168.8.118:5200",      # ✅ IP адрес в сети
  "http://192.168.8.118:8000",      # ✅ API также доступна
]
```

---

## 🔒 Безопасность

⚠️ **Важно**: Эта конфигурация делает сервер доступным для всех в локальной сети!

Если нужна безопасность:
1. Используйте firewall
2. Ограничьте доступ в firewall для портов 5200 и 8000
3. Запускайте только на `localhost` когда не нужно удаленное подключение

---

## 🚀 Проверка что Работает

```bash
# Проверить что frontend доступен
curl http://192.168.8.118:5200

# Проверить что backend доступен
curl http://192.168.8.118:8000/health

# Должны получить ответы
```

---

## 💡 Советы

1. **Порты заняты?** Измените в конфигурации
2. **IP адрес другой?** Обновите 192.168.8.118 на ваш IP в config.py
3. **CORS ошибки?** Добавьте новый адрес в `CORS_ORIGINS` в config.py

---

## 📋 Для Разных IP Адресов

Если ваш IP адрес не 192.168.8.118:

1. **Найти свой IP**:
   ```powershell
   ipconfig
   ```
   Найти строку "IPv4 Address"

2. **Обновить config.py**:
   ```python
   CORS_ORIGINS: list[str] = [
       # ... существующие ...
       "http://ВАШ_IP:5200",
       "http://ВАШ_IP:8000",
   ]
   ```

3. **Перезагрузить backend**

---

## ✨ Готово!

Теперь серверы доступны:
- 🖥️ **Локально**: http://localhost:5200
- 🌐 **В сети**: http://192.168.8.118:5200

