import pytest
from playwright.sync_api import Page
from typing import Generator
import allure
import socket
from urllib.parse import urlparse


@pytest.fixture(scope="function")
def page(browser, request) -> Generator[Page, None, None]:
    """Фикстура для создания новой страницы"""
    # Получаем имя теста для отчетов
    test_name = request.node.name

    context = browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        locale='ru-RU',
        timezone_id='Europe/Moscow',
        # Убрали timeout - его нет в new_context
        # record_video_dir=None,  # тоже убираем, если не используется
        # Вместо этого можно использовать другие параметры:
        java_script_enabled=True,
        bypass_csp=True,
        ignore_https_errors=True
    )

    # Устанавливаем user-agent
    context.set_extra_http_headers({
        'Accept-Language': 'ru-RU,ru;q=0.9',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    })

    page = context.new_page()

    # Устанавливаем таймауты для ожиданий
    page.set_default_navigation_timeout(30000)  # Таймаут для навигации
    page.set_default_timeout(15000)  # Таймаут для других операций

    # Логируем начало теста
    print(f"\n🚀 Запуск теста: {test_name}")

    yield page

    # Закрываем контекст
    context.close()


@pytest.fixture(scope="session")
def browser(playwright):
    """Фикстура для браузера с настройками"""
    # Запускаем браузер с настройками
    browser = playwright.chromium.launch(
        headless=False,  # Для отладки оставляем видимым
        args=[
            '--disable-blink-features=AutomationControlled',
            '--disable-dev-shm-usage',
            '--no-sandbox',
            '--start-maximized'
        ],
        slow_mo=100  # Замедление для наглядности
    )

    yield browser
    browser.close()


@pytest.fixture(scope="session")
def playwright():
    """Фикстура для Playwright"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        yield p


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для получения статуса теста"""
    outcome = yield
    rep = outcome.get_result()

    # Сохраняем результат теста
    setattr(item, "rep_" + rep.when, rep)

    # Делаем скриншот при падении
    if rep.when == "call" and rep.failed:
        try:
            if "page" in item.funcargs:
                page = item.funcargs["page"]
                screenshot = page.screenshot(full_page=True, type="png")

                allure.attach(
                    screenshot,
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception as e:
            print(f"Не удалось сделать скриншот при падении: {e}")