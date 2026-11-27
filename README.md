# HW 4 Pizza API tests

Автотесты для REST API учебного приложения [TestProject](https://github.com/NZRV-88/TestProject) (заказ пиццы).
Стек: Python, pytest, requests, Allure.

## Что покрыто

- `POST /orders` - создание заказа: позитивный сценарий, расчёт цены, 400 при некорректных данных
- `GET /orders`, `GET /orders/{id}` - получение заказов, 404 и 400 для неверного id
- `PATCH /orders/{id}/status` - смена статуса, допустимые и недопустимые переходы
- `DELETE /orders/{id}?reason=...` - отмена заказа

Всего 34 теста. Проверяются статус-коды, структура и содержимое ответов.

## Структура проекта

- `config/` - настройки (адрес приложения, таймаут)
- `clients/` - API-клиент
- `data/` - тестовые данные
- `tests/` - тесты и фикстуры
- `docs/` - скриншот Allure-отчёта

## Тестовые данные

Базовый заказ лежит в `data/order_data.py`: адрес London, Damou, 1, кв. 13, индекс 2012; одна позиция Tea, размер LARGE, 2 шт. Негативные тесты берут этот заказ и портят в нём одно поле.

## Как запустить

1. Запустить тестируемое приложение (нужен Docker):
   ```
   git clone https://github.com/NZRV-88/TestProject.git
   cd TestProject
   docker compose up --build
   ```
   Приложение будет на http://localhost:8080, Swagger: http://localhost:8080/swagger-ui/index.html

2. В другом терминале (проект pizza-api-tests), в папке с тестами, установить зависимости:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Запустить тесты:
   ```
   pytest
   ```
   Если приложение работает по другому адресу, задайте переменную окружения `BASE_URL`.

4. Открыть Allure-отчёт (нужен установленный Allure Commandline):
   ```
   allure serve allure-results
   ```

## Отчёт

![Allure report](docs/allure-report.png)
