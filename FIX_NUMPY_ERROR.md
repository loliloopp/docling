# 🔧 Fix: NumPy Compilation Error

**Проблема**: Ошибка при установке numpy - нет C++ компилятора

```
ERROR: Unknown compiler(s): [['icl'], ['cl'], ['cc'], ['gcc'], ['clang'], ['clang-cl'], ['pgcc']]
```

---

## ✅ Решение

### Шаг 1: Очистить Виртуальное Окружение

```powershell
# 1. Убедиться что вы в папке backend
cd backend

# 2. Деактивировать venv
deactivate

# 3. Удалить старое venv
rmdir /s venv

# 4. Создать новое venv
python -m venv venv

# 5. Активировать venv
venv\Scripts\activate

# 6. Обновить pip
python -m pip install --upgrade pip
```

### Шаг 2: Установить Зависимости

```powershell
# Установить требуемые пакеты
pip install -r requirements.txt
```

**Ключевые моменты:**
- ✅ `pandas==2.1.4` уже имеет pre-compiled wheels для Windows
- ✅ `numpy>=1.24.0` будет использовать pre-compiled версию
- ✅ Не требуется C++ компилятор

### Шаг 3: Запустить Backend

```powershell
python -m app.main
```

---

## 🚀 Полные Команды

Скопируйте и запустите эти команды по порядку:

```powershell
# 1. Перейти в папку backend (один раз из корня проекта)
cd backend

# 2. Убедиться что venv деактивирована
deactivate

# 3. Удалить старое venv
rmdir /s venv

# 4. Создать новое venv
python -m venv venv

# 5. Активировать venv
venv\Scripts\activate

# 6. Обновить pip (важно!)
python -m pip install --upgrade pip

# 7. Установить зависимости
pip install -r requirements.txt

# 8. Запустить backend
python -m app.main
```

---

## ✨ Что Было Изменено

- ✅ **requirements.txt** - Обновлен для использования pre-compiled wheels
- ✅ Добавлена явная версия numpy которая совместима
- ✅ Убран старый venv с конфликтами

---

## 🎯 Если Ошибка "cd : Не удается найти путь"

Это значит вы уже в папке backend. Не нужно делать `cd backend` еще раз!

```powershell
# ❌ НЕПРАВИЛЬНО (вы уже в backend)
PS backend> cd backend

# ✅ ПРАВИЛЬНО
PS backend> deactivate
```

---

## 🎉 Результат

Когда всё работает:

```
pip install -r requirements.txt

Successfully installed fastapi-0.104.1 uvicorn-0.24.0 python-multipart-0.0.6 
pydantic-2.5.0 pydantic-settings-2.1.0 docling-2.61.1 docling-core-2.50.1 
docling-parse-4.7.0 pandas-2.1.4 openpyxl-3.1.5 python-dotenv-1.0.0 numpy-1.26.4
```

И затем:

```
python -m app.main

INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

## 🆘 Если Не Работает

Попробуйте установить по отдельности:

```powershell
pip install numpy
pip install pandas
pip install fastapi
pip install docling
```

Если даже отдельно не работают, может потребоваться:
- Обновить Python до последней версии (https://www.python.org/)
- Или установить Microsoft C++ Build Tools (https://visualstudio.microsoft.com/visual-cpp-build-tools/)

