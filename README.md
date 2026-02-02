# Автоматизация тестирования логина на Sauce Demo

Проект для автоматизированного тестирования функциональности авторизации на сайте https://www.saucedemo.com/

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Запуск тестов

### Локальный запуск

```bash
# Запуск всех тестов
pytest tests/ -v

# Запуск с генерацией Allure отчетов
pytest tests/ -v --alluredir=allure-results

# Просмотр Allure отчетов (после генерации)
allure serve allure-results
```

### Запуск в Docker

**docker-compose**

```bash
# Сборка и запуск тестов
docker-compose up --build

# Только запуск (после сборки)
docker-compose up
```
