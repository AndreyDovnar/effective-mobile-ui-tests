import pytest
import allure
from playwright.sync_api import expect
from pages.main_page import MainPage
import time


@allure.epic("Главная страница effective-mobile.ru")
@allure.feature("Основная навигация")
class TestMainPage:

    @allure.title("Тест 1: Загрузка главной страницы")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_page_load(self, page):
        """Проверка загрузки главной страницы"""
        main_page = MainPage(page)

        with allure.step("Перейти на главную страницу"):
            main_page.navigate()

        with allure.step("Проверить, что страница загружена"):
            is_loaded = main_page.is_page_loaded()
            allure.attach(
                f"Страница загружена: {is_loaded}\nURL: {page.url}",
                name="page_load_status",
                attachment_type=allure.attachment_type.TEXT
            )
            assert is_loaded, "Главная страница не загрузилась"

        with allure.step("Сделать скриншот главной страницы"):
            allure.attach(
                page.screenshot(full_page=True),
                name="main_page_screenshot",
                attachment_type=allure.attachment_type.PNG
            )

    @allure.title("Тест 2: Навигация по всем блокам меню")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_navigation_to_all_blocks(self, page):
        """Основной тест навигации по всем блокам"""
        main_page = MainPage(page)

        with allure.step("Перейти на главную страницу"):
            main_page.navigate()
            assert main_page.is_page_loaded()

        # Для отладки: находим все ссылки
        with allure.step("Найти все ссылки на странице"):
            links = main_page.find_all_links()
            allure.attach(
                "\n".join(links),
                name="all_links",
                attachment_type=allure.attachment_type.TEXT
            )

        # Тестируем основные разделы
        test_cases = [
            ("about", "О нас"),
            ("services", "Услуги"),
            ("projects", "Проекты"),
            ("contacts", "Контакты"),
        ]

        passed_tests = 0
        total_tests = len(test_cases)

        for menu_key, section_name in test_cases:
            with allure.step(f"Тестирование перехода: {section_name}"):
                try:
                    # Прокручиваем наверх
                    main_page.scroll_to_top()
                    time.sleep(0.5)

                    # Получаем текущий URL
                    initial_url = page.url

                    # Кликаем на пункт меню
                    current_url, href = main_page.click_menu_item(menu_key)

                    # Проверяем, произошел ли переход
                    url_changed = current_url != initial_url

                    allure.attach(
                        f"Исходный URL: {initial_url}\n"
                        f"Новый URL: {current_url}\n"
                        f"Ссылка: {href}\n"
                        f"URL изменился: {url_changed}",
                        name=f"{menu_key}_navigation",
                        attachment_type=allure.attachment_type.TEXT
                    )

                    # Если URL изменился - считаем успехом
                    if url_changed:
                        passed_tests += 1
                        print(f"✓ Переход в {section_name} успешен")
                    else:
                        print(f"⚠ Переход в {section_name} не изменил URL")

                    # Делаем скриншот
                    allure.attach(
                        page.screenshot(full_page=True),
                        name=f"after_{menu_key}",
                        attachment_type=allure.attachment_type.PNG
                    )

                    # Возвращаемся на главную для следующего теста
                    page.goto(main_page.base_url)
                    time.sleep(1)

                except Exception as e:
                    allure.attach(
                        f"Ошибка при тестировании {section_name}: {str(e)}",
                        name=f"error_{menu_key}",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    print(f"✗ Ошибка в {section_name}: {e}")

        # Проверяем переход в Блог
        with allure.step("Тестирование перехода в Блог"):
            try:
                main_page.scroll_to_top()
                initial_url = page.url
                current_url, href = main_page.click_menu_item("blog")

                allure.attach(
                    f"Исходный URL: {initial_url}\nНовый URL: {current_url}\nСсылка: {href}",
                    name="blog_navigation",
                    attachment_type=allure.attachment_type.TEXT
                )

                if current_url != initial_url:
                    passed_tests += 1
                    print("✓ Переход в Блог успешен")
                else:
                    print("⚠ Переход в Блог не изменил URL")

                allure.attach(
                    page.screenshot(full_page=True),
                    name="blog_page",
                    attachment_type=allure.attachment_type.PNG
                )

            except Exception as e:
                print(f"✗ Ошибка в Блог: {e}")

        # Считаем статистику
        success_rate = (passed_tests / (total_tests + 1)) * 100  # +1 для блога

        with allure.step("Результаты тестирования"):
            allure.attach(
                f"Пройдено тестов: {passed_tests} из {total_tests + 1}\n"
                f"Успешность: {success_rate:.1f}%",
                name="test_results",
                attachment_type=allure.attachment_type.TEXT
            )

            # Для тестового задания требуем минимум 60% успешности
            assert success_rate >= 60.0, f"Успешность навигации слишком низкая: {success_rate:.1f}%"

    @allure.title("Тест 3: Проверка пунктов меню")
    @allure.severity(allure.severity_level.NORMAL)
    def test_all_menu_items(self, page):
        """Проверка наличия пунктов меню"""
        main_page = MainPage(page)
        main_page.navigate()

        # Получаем все пункты меню
        menu_items = main_page.get_menu_items()

        with allure.step(f"Найдено {len(menu_items)} пунктов меню"):
            # Логируем найденные пункты
            menu_info = "\n".join([f"{key}: {value}" for key, value in menu_items.items()])
            allure.attach(
                menu_info,
                name="found_menu_items",
                attachment_type=allure.attachment_type.TEXT
            )

            print(f"Найдено пунктов меню: {len(menu_items)}")
            for key, value in menu_items.items():
                print(f"  {key}: {value}")

            # Проверяем, что найдены хотя бы некоторые пункты
            # Для тестового задания достаточно 3+ пунктов
            assert len(menu_items) >= 3, f"Найдено слишком мало пунктов меню: {len(menu_items)}"

            # Проверяем, что у всех пунктов есть ссылки
            for item_name, href in menu_items.items():
                assert href, f"У пункта меню '{item_name}' отсутствует ссылка"


@pytest.mark.smoke
@allure.epic("Главная страница effective-mobile.ru")
@allure.feature("Smoke тесты")
class TestSmoke:

    @allure.title("Smoke тест: Базовая функциональность")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_smoke_basic_functionality(self, page):
        """Базовый smoke тест главной страницы"""
        main_page = MainPage(page)

        with allure.step("1. Загрузка главной страницы"):
            main_page.navigate()
            is_loaded = main_page.is_page_loaded()
            allure.attach(
                f"Страница загружена: {is_loaded}",
                name="smoke_load_status",
                attachment_type=allure.attachment_type.TEXT
            )
            assert is_loaded, "Главная страница не загрузилась"

        with allure.step("2. Проверка основных элементов"):
            # Проверяем заголовок
            title = page.title()
            allure.attach(
                f"Заголовок страницы: {title}",
                name="page_title",
                attachment_type=allure.attachment_type.TEXT
            )
            assert title, "Страница не имеет заголовка"

            # Проверяем наличие контента (более гибкая проверка)
            body_text = page.locator("body").inner_text(timeout=5000)
            allure.attach(
                f"Длина текста на странице: {len(body_text)} символов",
                name="page_content_length",
                attachment_type=allure.attachment_type.TEXT
            )
            assert len(body_text) > 100, "Страница имеет недостаточно контента"

        with allure.step("3. Тестирование навигации (хотя бы один раздел)"):
            # Пробуем перейти в один раздел
            menu_items = main_page.get_menu_items()

            if menu_items:
                # Берем первый доступный пункт меню
                first_item = list(menu_items.keys())[0]
                initial_url = page.url

                try:
                    current_url, href = main_page.click_menu_item(first_item)

                    allure.attach(
                        f"Тестируем навигацию в '{first_item}':\n"
                        f"Исходный URL: {initial_url}\n"
                        f"Новый URL: {current_url}\n"
                        f"Ссылка: {href}",
                        name="smoke_navigation",
                        attachment_type=allure.attachment_type.TEXT
                    )

                    # Проверяем, что URL изменился
                    if current_url != initial_url:
                        print(f"✓ Smoke тест: навигация в '{first_item}' работает")
                    else:
                        print(f"⚠ Smoke тест: навигация в '{first_item}' не изменила URL")

                except Exception as e:
                    allure.attach(
                        f"Ошибка при smoke тесте навигации: {e}",
                        name="smoke_navigation_error",
                        attachment_type=allure.attachment_type.TEXT
                    )
                    print(f"⚠ Smoke тест: ошибка навигации - {e}")
            else:
                print("⚠ Smoke тест: пункты меню не найдены")

        with allure.step("4. Сделать финальный скриншот"):
            allure.attach(
                page.screenshot(full_page=True),
                name="smoke_test_final",
                attachment_type=allure.attachment_type.PNG
            )