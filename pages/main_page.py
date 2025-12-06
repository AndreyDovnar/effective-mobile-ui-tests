from playwright.sync_api import Page
import time
from typing import Dict, Tuple


class MainPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://effective-mobile.ru"
        self._define_locators()

    def _define_locators(self):
        """Определение локаторов для реального сайта effective-mobile.ru"""
        # Используем более гибкие локаторы, основанные на фактической структуре сайта
        self.locators = {
            # Меню навигации - используем частичные совпадения текста
            "menu_about": "a:has-text('О нас'), a:has-text('About'), [href*='about'], [href*='#about']",
            "menu_services": "a:has-text('Услуги'), a:has-text('Services'), [href*='services'], [href*='#services']",
            "menu_projects": "a:has-text('Проекты'), a:has-text('Projects'), [href*='projects'], [href*='#projects']",
            "menu_contacts": "a:has-text('Контакты'), a:has-text('Contacts'), [href*='contacts'], [href*='#contact']",
            "menu_blog": "a:has-text('Блог'), a:has-text('Blog'), [href*='blog']",

            # Основные элементы страницы
            "header": "header, .header, [class*='header'], nav, .nav, [class*='navigation']",
            "main_content": "main, .main, .content, section",
            "footer": "footer, .footer",

            # Логотип
            "logo": ".logo, [class*='logo'], a[href='/'], a[href*='effective-mobile']:has(img)",

            # Cookie banner (если есть)
            "cookie_accept": "button:has-text('Принять'), button:has-text('Accept'), button:has-text('Согласен'), .cookie-accept"
        }

    def navigate(self):
        """Переход на главную страницу"""
        print(f"Переход на {self.base_url}")
        self.page.goto(self.base_url, wait_until="domcontentloaded")
        self._wait_for_page_load()
        self._handle_popups()

    def _wait_for_page_load(self):
        """Ожидание загрузки страницы"""
        try:
            # Ждем загрузки body
            self.page.wait_for_selector("body", timeout=10000)
            # Даем время на загрузку контента
            time.sleep(2)
        except Exception as e:
            print(f"Предупреждение при ожидании загрузки: {e}")

    def _handle_popups(self):
        """Обработка всплывающих окон"""
        popup_selectors = [
            "button:has-text('Принять')",
            "button:has-text('Accept')",
            "button:has-text('Согласен')",
            ".cookie-consent button",
            ".modal-close",
            "button.close",
            "[aria-label='Close']"
        ]

        for selector in popup_selectors:
            try:
                element = self.page.locator(selector)
                if element.count() > 0 and element.first.is_visible(timeout=2000):
                    print(f"Закрываю попап: {selector}")
                    element.first.click()
                    time.sleep(0.5)
            except:
                continue

    def click_menu_item(self, item_name: str) -> Tuple[str, str]:
        """Клик по пункту меню с улучшенной логикой поиска"""
        locator_key = f"menu_{item_name}"
        if locator_key not in self.locators:
            raise ValueError(f"Локатор для '{item_name}' не найден")

        selector = self.locators[locator_key]
        print(f"Поиск элемента меню '{item_name}' по селектору: {selector}")

        try:
            # Ищем элемент
            element = self.page.locator(selector).first
            element.scroll_into_view_if_needed()

            # Проверяем видимость
            if not element.is_visible(timeout=5000):
                print(f"Элемент '{item_name}' не виден, ищу альтернативные варианты...")

            # Получаем URL перед кликом
            href = element.get_attribute("href") or ""
            old_url = self.page.url

            # Кликаем
            element.click(force=True)
            time.sleep(1)  # Даем время для навигации

            # Получаем новый URL
            new_url = self.page.url

            print(f"Клик по '{item_name}': {old_url} -> {new_url}")
            return new_url, href

        except Exception as e:
            print(f"Ошибка при клике на '{item_name}': {e}")
            # Делаем скриншот для отладки
            self.page.screenshot(path=f"debug_{item_name}.png")
            return self.page.url, ""

    def is_page_loaded(self) -> bool:
        """Проверка загрузки страницы"""
        try:
            # Проверяем, что URL содержит домен
            if "effective-mobile.ru" not in self.page.url:
                return False

            # Проверяем, что страница имеет контент
            body = self.page.locator("body")
            if not body.is_visible(timeout=5000):
                return False

            # Проверяем наличие какого-либо контента
            page_text = self.page.locator("body").inner_text(timeout=5000)
            if len(page_text.strip()) < 100:  # Минимум 100 символов текста
                print(f"Мало текста на странице: {len(page_text)} символов")
                return False

            return True

        except Exception as e:
            print(f"Ошибка при проверке загрузки страницы: {e}")
            return False

    def get_menu_items(self) -> Dict[str, str]:
        """Получение всех пунктов меню с улучшенной логикой поиска"""
        items = {}

        # Список пунктов для поиска
        menu_items_to_find = ["about", "services", "projects", "contacts", "blog"]

        for item_name in menu_items_to_find:
            locator_key = f"menu_{item_name}"
            selector = self.locators[locator_key]

            try:
                # Ищем все элементы по селектору
                elements = self.page.locator(selector)
                count = elements.count()

                if count > 0:
                    # Берем первый видимый элемент
                    for i in range(min(count, 3)):  # Проверяем первые 3 элемента
                        element = elements.nth(i)
                        if element.is_visible(timeout=2000):
                            href = element.get_attribute("href") or ""
                            items[item_name] = href
                            print(f"Найден пункт меню '{item_name}': {href}")
                            break

            except Exception as e:
                print(f"Ошибка при поиске пункта '{item_name}': {e}")
                continue

        return items

    def find_all_links(self):
        """Найти все ссылки на странице для отладки"""
        links = self.page.locator("a").all()
        result = []

        for i, link in enumerate(links[:20]):  # Первые 20 ссылок
            try:
                text = link.inner_text(timeout=1000) or ""
                href = link.get_attribute("href") or ""
                if href and ("about" in href.lower() or "services" in href.lower() or
                             "projects" in href.lower() or "contacts" in href.lower() or
                             "blog" in href.lower()):
                    result.append(f"{i}: '{text}' -> {href}")
            except:
                continue

        return result

    def scroll_to_top(self):
        """Прокрутка наверх"""
        self.page.evaluate("window.scrollTo(0, 0)")
        time.sleep(0.5)