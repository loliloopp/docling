# 🔧 Fix: Python 3.13 Compatibility

**Проблема**: Вы используете **Python 3.13**, но pandas 2.1.4 не имеет pre-compiled wheel для Python 3.13

```
ERROR: Unknown compiler(s): gcc, clang, cl, icl, pgcc
ERROR: Failed to build 'pandas'
```

---

## ✅ Решение 1: Обновить requirements.txt (РЕКОМЕНДУЕТСЯ)

requirements.txt уже обновлен для Python 3.13:

```
pandas>=2.2.0   # Теперь поддерживает Python 3.13
numpy>=2.0.0    # Новая версия с wheels для 3.13
```

### Шаги:

```powershell
# 1. Перейти в backend
cd backend

# 2. Удалить старое venv (важно!)
rmdir /s venv

# 3. Создать новое venv
python -m venv venv

# 4. Активировать
venv\Scripts\activate

# 5. Обновить pip
python -m pip install --upgrade pip

# 6. Установить обновленные зависимости
pip install -r requirements.txt
```

**Это должно работать!** ✅

---

## ✅ Решение 2: Использовать Python 3.12 (Альтернатива)

Если обновление не поможет, используйте Python 3.12 (более совместим):

1. **Скачать Python 3.12**: https://www.python.org/downloads/release/python-3120/
2. **Установить** (при установке выбрать "Add Python to PATH")
3. **Проверить версию**:
   ```powershell
   python --version  # Должно быть 3.12.x
   ```
4. **Повторить установку**:
   ```powershell
   cd backend
   rmdir /s venv
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

---

## ✅ Решение 3: Установить C++ Build Tools

Если хотите оставить Python 3.13, установите компилятор:

**Microsoft C++ Build Tools**:
1. Скачать: https://visualstudio.microsoft.com/visual-cpp-build-tools/
2. Установить
3. Перезагрузить ПК
4. Повторить установку:
   ```powershell
   cd backend
   rmdir /s venv
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

---

## 📝 Какая Версия Python у Вас?

Проверьте:
```powershell
python --version
```

| Версия | Рекомендация |
|--------|-------------|
| Python 3.10 | ✅ Оптимально |
| Python 3.11 | ✅ Хорошо |
| Python 3.12 | ✅ Хорошо |
| Python 3.13 | ✅ Работает (требует обновлений) |

---

## 🚀 Проверка что всё Работает

После установки:

```powershell
# Активировать venv
venv\Scripts\activate

# Проверить что packages установлены
pip list

# Должны быть:
# - fastapi
# - pandas
# - numpy
# - docling
# и другие

# Запустить backend
python -m app.main

# Должно увидеть:
# INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

## ✨ Что Было Обновлено

- ✅ **requirements.txt** - Обновлены версии для Python 3.13
  - pandas 2.1.4 → pandas>=2.2.0 (поддерживает 3.13)
  - numpy -> numpy>=2.0.0 (поддерживает 3.13)

---

## 🎯 Приоритет Решений

1. **Первый**, попробуйте **Решение 1** (обновленные requirements) - 99% должно сработать
2. **Если не сработало**, используйте **Решение 2** (Python 3.12)
3. **Если очень надо Python 3.13**, установите **Решение 3** (C++ Build Tools)

---

## 🆘 Если Не Работает

```powershell
# Полный reset:

# 1. Выйти из venv
deactivate

# 2. Удалить старое venv
rmdir /s venv

# 3. Очистить pip cache
pip cache purge

# 4. Создать новое venv
python -m venv venv

# 5. Активировать
venv\Scripts\activate

# 6. Обновить pip
python -m pip install --upgrade pip

# 7. Установить (с более verbose output для debug)
pip install -r requirements.txt -v
```

---

## 🎉 Готово!

Выберите **Решение 1** - это должно сработать! 🚀

