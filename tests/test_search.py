"""Тесты поиска товаров и карточки товара."""
import pytest

from pages.main_page import MainPage
from pages.search_page import SearchPage
from pages.product_page import ProductPage


@pytest.mark.search
def test_search_existing_product(driver, base_url):
    """Тест 4. Поиск существующего товара возвращает результаты."""
    main = MainPage(driver, base_url)
    main.open_home()
    main.search("MacBook")

    results = SearchPage(driver, base_url)
    assert results.products_count() > 0, "По запросу 'MacBook' ничего не найдено"

    names = " ".join(results.product_names()).lower()
    assert "macbook" in names, "В результатах нет товара со словом 'MacBook'"


@pytest.mark.search
def test_search_nonexistent_product(driver, base_url):
    """Тест 5. Поиск несуществующего товара показывает сообщение об отсутствии."""
    main = MainPage(driver, base_url)
    main.open_home()
    main.search("zzzqqqxxx123notexist")

    results = SearchPage(driver, base_url)
    assert results.has_no_results(), "Ожидалось сообщение об отсутствии товаров"


@pytest.mark.search
def test_open_product_card(driver, base_url):
    """Тест 6. Из результатов поиска открывается карточка товара."""
    main = MainPage(driver, base_url)
    main.open_home()
    main.search("iPhone")

    results = SearchPage(driver, base_url)
    assert results.products_count() > 0
    results.find_all(SearchPage.PRODUCT_TITLES)[0].click()

    product = ProductPage(driver, base_url)
    assert product.heading(), "Заголовок карточки товара пуст"
