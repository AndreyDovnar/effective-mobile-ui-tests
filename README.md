# 🚀 UI Автоматизация тестирования для effective-mobile.ru

Проект автоматизации UI-тестов для главной страницы [effective-mobile.ru](https://effective-mobile.ru) в рамках тестового задания.

## 📋 Технический стек

- **Python 3.10+** - основной язык программирования
- **Playwright** - инструмент для автоматизации браузеров
- **Pytest** - фреймворк для написания тестов
- **Allure** - система отчетности
- **Docker** - контейнеризация
- **Page Object Pattern** - архитектурный паттерн

## ✅ Выполненные требования

### 1. UI тесты:
- [x] Тесты на главную страницу effective-mobile.ru
- [x] Проверка переходов по всем блокам (О нас, Контакты и пр.)
- [x] Проверка локаторов и URL
- [x] Использование паттерна Page Object
- [x] Использование Allure для отчетов
- [x] Оптимизированное решение с обработкой ошибок

### 2. Docker:
- [x] Dockerfile для сборки и запуска тестов
- [x] Подробная инструкция по запуску

## 🚀 Быстрый старт

### Вариант 1: Локальный запуск (рекомендуется)

1. **Клонирование и настройка**
```bash
git clone [<repository-url>](https://github.com/AndreyDovnar/effective-mobile-ui-tests.git)
cd effective-mobile-ui-tests

# Создание виртуального окружения (опционально)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows
# effective-mobile-ui-tests
