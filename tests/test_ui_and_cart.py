"""Тесты элементов интерфейса и работы с корзиной."""
import pytest

from pages.main_page import MainPage
from pages.search_page import SearchPage


@pytest.mark.ui
def test_featured_products_displayed(driver, base_url):
    """Тест 11. На главной странице отображаются товары (featured)."""
    page = MainPage(driver, base_url)
    page.open_home()

    assert page.featured_count() > 0, "На главной не найдено ни одного товара"


@pytest.mark.ui
def test_account_menu_has_register_and_login(driver, base_url):
    """Тест 12. В шапке есть ссылки на регистрацию и вход."""
    page = MainPage(driver, base_url)
    page.open_home()

    # ссылки лежат в выпадающем меню «My Account» и присутствуют в DOM
    assert page.is_present(MainPage.REGISTER_LINK), "Нет ссылки на регистрацию"
    assert page.is_present(MainPage.LOGIN_LINK), "Нет ссылки на вход"


@pytest.mark.cart
def test_add_product_to_cart(driver, base_url):
    """Тест 13. Товар из результатов поиска добавляется в корзину."""
    main = MainPage(driver, base_url)
    main.open_home()
    main.search("MacBook")

    results = SearchPage(driver, base_url)
    assert results.products_count() > 0
    results.add_first_to_cart()

    # после добавления в шапке появляется уведомление об успехе
    success = main.is_present(
        (
            "css selector",
            ".alert-success, #alert .alert-success, .toast-body",
        ),
        timeout=10,
    )
    cart_label = main.cart_label()
    assert success or "1" in cart_label, (
        "Корзина не обновилась после добавления товара"
    )
