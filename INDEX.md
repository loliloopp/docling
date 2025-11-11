# 📑 Documentation Index

Полный индекс всей документации проекта Docling Document Processor.

---

## 🎯 Начните Отсюда

### Первый Запуск?
1. 👉 [**QUICKSTART.md**](QUICKSTART.md) - запустить за 5 минут
2. 📖 [**ИНСТРУКЦИЯ.md**](ИНСТРУКЦИЯ.md) - русская инструкция
3. 🌐 [**README.md**](README.md) - полное описание

### Подробная Установка?
- 🔧 [**SETUP.md**](SETUP.md) - детальная инструкция
- 💻 [**Makefile**](Makefile) - удобные команды

---

## 📚 Полная Документация

### Основные Документы

| Документ | Содержание | Для кого |
|----------|-----------|---------|
| [**README.md**](README.md) | Полное описание проекта, возможности, API | Все |
| [**QUICKSTART.md**](QUICKSTART.md) | Запуск за 5 минут | Новички |
| [**ИНСТРУКЦИЯ.md**](ИНСТРУКЦИЯ.md) | Инструкция на русском | Русскоязычные пользователи |
| [**SETUP.md**](SETUP.md) | Подробная установка | Разработчики |

### Для Разработчиков

| Документ | Содержание | Уровень |
|----------|-----------|--------|
| [**ARCHITECTURE.md**](ARCHITECTURE.md) | Архитектура проекта, data flow | Средний |
| [**DEVELOPMENT.md**](DEVELOPMENT.md) | Разработка, добавление функций | Продвинутый |
| [**TESTING.md**](TESTING.md) | Тестирование, примеры тестов | Средний |
| [**CONTRIBUTING.md**](CONTRIBUTING.md) | Как контрибьютить | Средний |

### Справочные Документы

| Документ | Содержание |
|----------|-----------|
| [**STATUS.md**](STATUS.md) | Текущий статус проекта |
| [**FILE_STRUCTURE.md**](FILE_STRUCTURE.md) | Структура файлов проекта |
| [**INDEX.md**](INDEX.md) | Этот файл - навигация |

### Конфигурационные Файлы

| Файл | Описание |
|------|---------|
| [**Makefile**](Makefile) | Команды для разработки |
| [**start-dev.bat**](start-dev.bat) | Запуск на Windows |
| [**start-dev.sh**](start-dev.sh) | Запуск на Linux/Mac |
| [**.gitignore**](.gitignore) | Git конфигурация |

---

## 🗺️ Карта Документации

### Для Пользователей
```
Хочу использовать приложение
├─ QUICKSTART.md (5 минут)
│  ├─ Быстрый запуск
│  └─ Первое использование
├─ ИНСТРУКЦИЯ.md (русский язык)
│  ├─ Загрузить документ
│  ├─ Отследить обработку
│  └─ Скачать результат
└─ README.md (полная информация)
   ├─ Возможности
   ├─ API Endpoints
   └─ Troubleshooting
```

### Для Разработчиков
```
Хочу разрабатывать проект
├─ SETUP.md (установка)
│  ├─ Требования
│  └─ Пошаговая установка
├─ ARCHITECTURE.md (понимание)
│  ├─ Архитектура
│  ├─ Data Flow
│  └─ Component Tree
├─ DEVELOPMENT.md (разработка)
│  ├─ Добавление функций
│  ├─ Debugging
│  └─ Best Practices
├─ TESTING.md (тестирование)
│  ├─ Unit тесты
│  ├─ Integration тесты
│  └─ E2E тесты
└─ CONTRIBUTING.md (контрибьютинг)
   ├─ Как помочь
   ├─ Git workflow
   └─ Pull Request process
```

### Для DevOps
```
Хочу задеплоить приложение
├─ SETUP.md (системные требования)
├─ backend/Dockerfile (контейнеризация)
├─ docker-compose.yml (если нужен)
└─ DEVELOPMENT.md (Production considerations)
```

---

## 🔍 Быстрый Поиск

### По Ключевому Слову

**API Endpoints**
- → [README.md - API Endpoints](README.md#-api-endpoints)
- → [DEVELOPMENT.md - API Layer](DEVELOPMENT.md#-api-layer)
- → [ARCHITECTURE.md - Endpoint Architecture](ARCHITECTURE.md#-endpoint-layer)

**Установка**
- → [SETUP.md](SETUP.md) - полная инструкция
- → [QUICKSTART.md](QUICKSTART.md) - быстрая версия
- → [docker-compose.yml](docker-compose.yml) - Docker

**Тестирование**
- → [TESTING.md](TESTING.md) - полное руководство
- → [DEVELOPMENT.md - Debugging Tests](DEVELOPMENT.md#-debugging-tests)

**Архитектура**
- → [ARCHITECTURE.md](ARCHITECTURE.md) - полная архитектура
- → [FILE_STRUCTURE.md](FILE_STRUCTURE.md) - структура файлов

**Разработка**
- → [DEVELOPMENT.md](DEVELOPMENT.md) - руководство разработки
- → [CONTRIBUTING.md](CONTRIBUTING.md) - как контрибьютить

**Проблемы**
- → [README.md - Troubleshooting](README.md#-troubleshooting)
- → [SETUP.md - Troubleshooting](SETUP.md#-troubleshooting)
- → [ИНСТРУКЦИЯ.md - Частые Проблемы](ИНСТРУКЦИЯ.md#-частые-проблемы)

---

## 📱 Документы по Ролям

### 👤 Конечный Пользователь
**Цель:** Использовать приложение
**Начните с:**
1. QUICKSTART.md (5 минут)
2. ИНСТРУКЦИЯ.md (русский)
3. README.md (полная информация)

**Ключевые разделы:**
- Как загрузить документ
- Как отследить обработку
- Как скачать результат
- Часто задаваемые вопросы

---

### 👨‍💻 Разработчик Backend
**Цель:** Добавить новую функцию
**Начните с:**
1. SETUP.md - установка
2. ARCHITECTURE.md - понимание
3. DEVELOPMENT.md - разработка

**Ключевые разделы:**
- Backend структура
- Как добавить новый endpoint
- Services и их использование
- Тестирование backend

**Полезные файлы:**
- `backend/app/routes/documents.py` - API endpoints
- `backend/app/services/` - бизнес-логика
- `backend/app/utils/` - утилиты

---

### 🎨 Разработчик Frontend
**Цель:** Добавить новый компонент
**Начните с:**
1. SETUP.md - установка
2. ARCHITECTURE.md - Component Tree
3. DEVELOPMENT.md - Front-end development

**Ключевые разделы:**
- Frontend структура
- React компоненты
- React Query использование
- Ant Design компоненты

**Полезные файлы:**
- `frontend/src/App.tsx` - главный компонент
- `frontend/src/widgets/` - основные компоненты
- `frontend/src/shared/api/` - API клиент

---

### 🧪 QA / Тестировщик
**Цель:** Тестировать приложение
**Начните с:**
1. QUICKSTART.md - запуск
2. TESTING.md - тестирование
3. README.md - документирование issues

**Ключевые разделы:**
- Ручное тестирование
- Test cases
- E2E тестирование
- Заполнение bug reports

---

### 🚀 DevOps / SRE
**Цель:** Задеплоить приложение
**Начните с:**
1. SETUP.md - системные требования
2. backend/Dockerfile
3. ARCHITECTURE.md - infrastructure

**Ключевые разделы:**
- Docker deployment
- Kubernetes setup (future)
- Environment variables
- Monitoring & Logging

---

### 📚 Документалист / Технический Писатель
**Цель:** Поддерживать документацию
**Начните с:**
1. FILE_STRUCTURE.md - структура проекта
2. DEVELOPMENT.md - как устроен проект
3. Все документы выше

**Ключевые разделы:**
- README.md - главная документация
- Все документы в корне проекта
- Комментарии в коде

---

## 🎓 Обучающие Последовательности

### "От Нуля к Герою" - 1 час
1. **QUICKSTART.md** (5 мин) - запустить приложение
2. **ИНСТРУКЦИЯ.md** (10 мин) - научиться использовать
3. **ARCHITECTURE.md** (20 мин) - понять архитектуру
4. **FILE_STRUCTURE.md** (15 мин) - навигация по кодом
5. **Экспериментирование** (10 мин) - пробовать сам

### "Полная Подготовка Разработчика" - 1 день
1. **SETUP.md** (30 мин)
2. **ARCHITECTURE.md** (45 мин)
3. **DEVELOPMENT.md** (1 час)
4. **TESTING.md** (45 мин)
5. **CONTRIBUTING.md** (30 мин)
6. **Практика** - сделать первое PR

### "Подготовка к Production" - 2 дня
1. Все выше +
2. **Настройка CI/CD** (1 час)
3. **Оптимизация Performance** (1 час)
4. **Добавление Аутентификации** (2 часа)
5. **Настройка Мониторинга** (1 час)
6. **Deployment Testing** (2 часа)

---

## 📞 Нужна Помощь?

### Документация Не Помогла?
1. Проверьте [Troubleshooting](README.md#-troubleshooting)
2. Читайте [SETUP.md - Troubleshooting](SETUP.md#-troubleshooting)
3. Откройте [Issue на GitHub](https://github.com/docling-project/docling/issues)

### Хотите Контрибьютить?
- Читайте [CONTRIBUTING.md](CONTRIBUTING.md)
- Смотрите [DEVELOPMENT.md](DEVELOPMENT.md)
- Следуйте [Process](CONTRIBUTING.md#-как-контрибьютить-код)

### Вопросы по Использованию?
- [README.md - FAQ](README.md)
- [ИНСТРУКЦИЯ.md - Советы](ИНСТРУКЦИЯ.md#-советы)
- [Docling Documentation](https://ds4sd.github.io/docling/)

---

## 📋 Контрольный Список Документации

- ✅ README.md - основная информация
- ✅ QUICKSTART.md - быстрый старт
- ✅ SETUP.md - подробная установка
- ✅ ИНСТРУКЦИЯ.md - русский язык
- ✅ ARCHITECTURE.md - архитектура
- ✅ DEVELOPMENT.md - разработка
- ✅ TESTING.md - тестирование
- ✅ CONTRIBUTING.md - контрибьютинг
- ✅ STATUS.md - текущий статус
- ✅ FILE_STRUCTURE.md - структура файлов
- ✅ INDEX.md - этот файл
- ✅ Makefile - команды
- ✅ start-dev.bat - Windows запуск
- ✅ start-dev.sh - Linux/Mac запуск

---

## 🎯 Ваша Текущая Позиция

**Вы читаете: INDEX.md - Документация Индекс**

### Что дальше?
- 👤 Пользователь? → Читайте [QUICKSTART.md](QUICKSTART.md)
- 👨‍💻 Разработчик? → Читайте [SETUP.md](SETUP.md)
- 🚀 DevOps? → Читайте [SETUP.md - Docker](SETUP.md#-установка-с-docker)
- 🎓 Учусь? → Читайте "Обучающие Последовательности" выше

---

**Хорошей работы! 🚀**

*Последнее обновление: 7 ноября 2025*

