# Mini-CRM with Google Integration

Это учебный проект мини-CRM системы, реализованный в рамках курса "Вайб-кодинг". Система позволяет управлять данными клиентов через API и автоматически выгружать отчеты в Google Sheets.

## 🚀 Основные возможности
* **REST API**: Реализовано на FastAPI для управления базой данных клиентов.
* **Dockerized**: Приложение полностью контейнеризировано с помощью Docker и Docker Compose.
* **Google Integration**: Автоматическое создание таблиц и запись данных через Google Drive и Google Sheets API.
* **Swagger UI**: Интерактивная документация доступна сразу после запуска.

## 🛠 Технологический стек
* **Backend**: Python 3.10, FastAPI, Uvicorn.
* **Database**: SQLite.
* **Infrastructure**: Docker, Docker Compose.
* **APIs**: Google Sheets API v4, Google Drive API v3.

## 📋 Инструкция по запуску

### 1. Подготовка Google OAuth2
1. Получите файл `client_secret.json` в Google Cloud Console.
2. Убедитесь, что ваш аккаунт добавлен в список "Test Users".
3. Запустите скрипт авторизации локально для генерации токена:
   ```bash
   python auth_init.py
   ```
   После прохождения авторизации в папке должен появиться файл `token.pickle`.

### 2. Запуск приложения
Соберите и запустите контейнеры:
```bash
docker-compose up -d --build
```
Приложение будет доступно по адресу: `http://localhost:8000`.

### 3. Документация и проверка
Интерфейс Swagger доступен здесь: `http://localhost:8000/docs`.

### 4. Генерация данных и выгрузка отчета
Для наполнения БД и создания отчета в Google Drive запустите:
```bash
python manage_data.py
```

## 📂 Структура проекта
* `app/main.py` — основной код FastAPI приложения.
* `google_service.py` — модуль для взаимодействия с Google API.
* `manage_data.py` — скрипт для генерации данных и инициализации отчета.
* `auth_init.py` — вспомогательный скрипт для первичной OAuth2 авторизации.
* `Dockerfile` & `docker-compose.yml` — конфигурация контейнеризации.
* `requirements.txt` — зависимости проекта.

## ⚠️ Безопасность
Файлы `client_secret.json` и `token.pickle` содержат конфиденциальные данные и **не должны** передаваться в публичные репозитории или архивы для проверки.
