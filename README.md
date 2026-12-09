# Book Tracker API

Бэкенд-сервис для учета прочитанных книг и управления личной библиотекой, построенный на базе **FastAPI** с использованием слоистой архитектуры.

## Архитектура проекта
* `api/` — роутеры и эндпоинты REST API
* `services/` — бизнес-логика приложения
* `repositories/` — слой доступа к данным (паттерн Repository)
* `models/` — ORM-модели базы данных
* `schemas/` — Pydantic-схемы валидации запросов и ответов
* `cache/` — слой кэширования (Redis)
* `core/` и `db/` — конфигурация, безопасность и подключение к БД
* `frontend/` — клиентская часть

## Стек технологий
* **Backend:** Python, FastAPI, Pydantic, SQLAlchemy
* **База данных и кэш:** PostgreSQL, Redis
* **Инфраструктура:** Docker, Docker Compose

## Быстрый запуск через Docker

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com
   cd book-tracker
   ```

2. Создайте файл `.env` на основе примера:
   ```bash
   cp .env.example .env
   ```

3. Запустите контейнеры:
   ```bash
   docker-compose up --build -d
   ```

После запуска документация Swagger доступна по адресу: `http://localhost:8000/docs`
