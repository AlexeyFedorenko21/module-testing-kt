"""Дымовые тесты: проверяем, что основные страницы магазина доступны."""
import pytest

from pages.main_page import MainPage
from pages.base_page import BasePage
from selenium.webdriver.common.by import By


@pytest.mark.smoke
def test_home_page_loads(driver, base_url):
    """Тест 1. Главная страница открывается и содержит логотип магазина."""
    page = MainPage(driver, base_url)
    page.open_home()

    assert "OpenCart" in page.title or "Your Store" in page.title
    assert page.is_present(MainPage.LOGO), "Логотип магазина не найден на главной"


@pytest.mark.smoke
def test_search_box_is_present(driver, base_url):
    """Тест 2. На главной странице присутствует поле поиска."""
    page = MainPage(driver, base_url)
    page.open_home()

    assert page.is_present(MainPage.SEARCH_INPUT), "Поле поиска отсутствует"
    assert page.is_present(MainPage.SEARCH_BUTTON), "Кнопка поиска отсутствует"


@pytest.mark.smoke
def test_contact_page_loads(driver, base_url):
    """Тест 3. Страница «Contact Us» открывается по прямой ссылке."""
    page = BasePage(driver, base_url)
    page.open("index.php?route=information/contact")

    heading = page.find_visible((By.CSS_SELECTOR, "#content h1"))
    assert "Contact" in heading.text, f"Неожиданный заголовок: {heading.text}"
