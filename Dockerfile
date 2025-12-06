FROM python:3.10-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    unzip \
    git \
    && rm -rf /var/lib/apt/lists/*

# Установка зависимостей Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Установка Playwright браузеров
RUN playwright install chromium

# Копирование исходного кода
COPY . .

# Создание директорий для отчетов
RUN mkdir -p /app/allure-results /app/reports

# Запуск тестов
CMD ["python", "run_tests.py"]