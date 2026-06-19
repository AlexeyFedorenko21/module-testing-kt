"""
Общие фикстуры pytest для запуска браузера и базовой настройки тестов.

Браузер запускается через Selenium Manager (встроен в Selenium 4.6+),
поэтому отдельно скачивать chromedriver не нужно.
"""
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


# Базовый адрес магазина OpenCart. Можно переопределить переменной окружения.
BASE_URL = os.getenv("BASE_URL", "http://localhost:8080")


def pytest_addoption(parser):
    """Добавляем ключи командной строки для управления запуском."""
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Браузер для тестов: chrome или firefox",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Запуск без открытия окна браузера",
    )
    parser.addoption(
        "--base-url",
        action="store",
        default=BASE_URL,
        help="Базовый адрес магазина OpenCart",
    )


@pytest.fixture(scope="session")
def base_url(request):
    """Базовый URL магазина, доступный во всех тестах."""
    return request.config.getoption("--base-url").rstrip("/")


@pytest.fixture
def driver(request):
    """
    Поднимает браузер перед тестом и гарантированно закрывает после.

    Окно разворачивается на весь экран, неявное ожидание — 5 секунд.
    """
    browser_name = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser_name == "firefox":
        from selenium.webdriver.firefox.options import Options as FFOptions

        options = FFOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
    else:
        options = Options()
        if headless:
            options.add_argument("--headless=new")
        # Флаги стабильности: без них Chrome иногда падает посреди сессии
        # (ошибки blink.mojom.WidgetHost / invalid session id).
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-extensions")
        options.add_argument("--remote-allow-origins=*")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(5)

    yield driver

    driver.quit()
