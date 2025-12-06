@echo off
echo Упрощенный запуск тестов для Windows
echo.

REM Проверяем Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Ошибка: Python не найден. Установите Python 3.10+
    pause
    exit 1
)

REM Создаем директории
if not exist "allure-results" mkdir allure-results
if not exist "reports" mkdir reports

echo Запуск тестов...
python -m pytest tests/ -v --html=reports/report.html --self-contained-html

if errorlevel 0 (
    echo.
    echo ✅ Тесты завершены успешно!
) else (
    echo.
    echo ⚠️  Некоторые тесты не прошли
)

echo.
echo Отчет сохранен в reports\report.html
echo.
pause