# Электронная торговая сеть - API Platform

### Платформа для управления иерархической сетью по продаже электроники с REST API интерфейсом.

## О проекте

Онлайн платформа для управления многоуровневой сетью продаж электроники, включающая:

* Заводы (уровень 0)

* Розничные сети (уровень 1)

* Индивидуальных предпринимателей (уровень 2)

Каждое звено сети имеет полную контактную информацию, продукты и отслеживание задолженности перед поставщиками.

## Возможности

* REST API с полным CRUD функционалом
* Иерархическая структура сети с автоматическим расчетом уровней
* Фильтрация и поиск по странам, городам, типам узлов
* Админ-панель с расширенными возможностями управления
* Контроль доступа только для активных сотрудников
* Отслеживание задолженностей

## Технологический стек

* Backend: Django 4.2 + Django REST Framework
* Database: PostgreSQL 10+
* Package Management: Poetry
* Testing: Django Test Framework

## 📦 Установка и запуск

1. Клонирование репозитория
```bash
git clone https://github.com/viki-ctr/electronic_online_net.git
```
2. Установка зависимостей
```bash
pip install poetry
poetry install
```
3.  Настройка базы данных
```bash
psql -U postgres
CREATE DATABASE electronic_online_net;
CREATE USER POSTGRES_USER WITH PASSWORD 'POSTGRES_PASSWORD';
GRANT ALL PRIVILEGES ON DATABASE electronic_online_net TO POSTGRES_USER;
\q
```
4. Миграции и суперпользователь
```bash
python manage.py migrate
python manage.py createsuperuser
```
5. Запуск сервера
```bash
python manage.py runserver
```

## API Endpoints

Основные endpoints:

* GET 	/api/network-nodes/	 Список всех узлов сети
* GET	      /api/contacts/	 Список контактов
* GET	     /api/products/	     Список продуктов

## Модели данных

### NetworkNode (Узел сети)

* name - Название
* node_type - Тип (factory/retail/entrepreneur)
* contact - Контактная информация
* products - Продукты
* supplier - Поставщик
* debt - Задолженность
* level - Уровень в иерархии
* created_at - Время создания

### Contact (Контакт)

* email - Email
* country - Страна
* city - Город
* street - Улица
* house_number - Номер дома

### Product (Продукт)

* name - Название
* model - Модель
* release_date - Дата выхода на рынок

## Аутентификация

Доступ к API имеют только активные пользователи:
```bash
import requests

url = "http://localhost:8000/api/network-nodes/"
headers = {
    "Authorization": "Token your_auth_token_here"
}

response = requests.get(url, headers=headers)
```

## Тестирование

```bash
python manage.py test network_app.tests
coverage run --source='.' manage.py test network_app.tests
coverage report
```

## Админ-панель

Админ-панель доступна по адресу: /admin/

## Лицензия 

Этот проект лицензирован под MIT License - смотрите файл LICENSE для деталей.
