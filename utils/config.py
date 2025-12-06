import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Конфигурация тестов"""
    BASE_URL = os.getenv("BASE_URL", "https://effective-mobile.ru")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    SLOW_MO = int(os.getenv("SLOW_MO", "200"))
    TIMEOUT = int(os.getenv("TIMEOUT", "15000"))
    VIEWPORT_WIDTH = int(os.getenv("VIEWPORT_WIDTH", "1920"))
    VIEWPORT_HEIGHT = int(os.getenv("VIEWPORT_HEIGHT", "1080"))

    @classmethod
    def print_config(cls):
        """Вывод конфигурации"""
        print("📋 Конфигурация тестов:")
        print(f"   Base URL: {cls.BASE_URL}")
        print(f"   Headless: {cls.HEADLESS}")
        print(f"   Slow Mo: {cls.SLOW_MO}ms")
        print(f"   Timeout: {cls.TIMEOUT}ms")
        print(f"   Viewport: {cls.VIEWPORT_WIDTH}x{cls.VIEWPORT_HEIGHT}")