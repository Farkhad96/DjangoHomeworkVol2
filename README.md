# SkyStore

Интернет-магазин цифровых товаров: плагины, примеры кода и полезные утилиты.

## Описание

SkyStore — учебный Django-проект интернет-магазина. Реализованы модели `Category`, `Product` и `Contact`, админ-панель, фикстуры и кастомная команда загрузки данных.

## Технологии

- Python 3.12+
- Django 6.x
- PostgreSQL
- Bootstrap 5
- Pillow, psycopg2-binary, ipython

## Установка и запуск

1. Клонируйте репозиторий и перейдите в каталог проекта.

2. Создайте виртуальное окружение и установите зависимости:

```bash
python3.13 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Скопируйте шаблон переменных окружения и при необходимости отредактируйте:

```bash
cp .env.example .env
```

4. Запустите PostgreSQL (через Docker):

```bash
docker compose up -d
```

5. Примените миграции, загрузите тестовые данные и создайте суперпользователя:

```bash
python manage.py migrate
python manage.py load_catalog
python manage.py createsuperuser
python manage.py runserver
```

6. Откройте в браузере:

- Главная: http://127.0.0.1:8000/
- Контакты: http://127.0.0.1:8000/contacts/
- Админка: http://127.0.0.1:8000/admin/

## Django Shell (задание 5)

```bash
python manage.py shell
```

Или выполните демо-скрипт для скриншотов:

```bash
python manage.py shell < scripts/shell_demo.py
```

## Фикстуры и кастомная команда

```bash
python manage.py loaddata categories products contacts
python manage.py load_catalog
```

Команда `load_catalog` удаляет существующие данные и загружает фикстуры заново.

## Структура проекта

- `config/` — настройки Django-проекта
- `catalog/` — приложение каталога (модели, views, fixtures)
- `catalog/fixtures/` — фикстуры категорий и продуктов
- `catalog/management/commands/load_catalog.py` — кастомная команда
- `css/` — статические стили (Bootstrap)
- `media/` — загружаемые изображения продуктов

## GitFlow

- `main` — стабильная ветка
- `develop` — ветка разработки
- `feature/*` — ветки для домашних заданий
