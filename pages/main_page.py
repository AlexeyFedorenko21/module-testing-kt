"""Главная страница магазина OpenCart."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class MainPage(BasePage):
    # --- локаторы (тема презентации «Поиск элементов») ---
    SEARCH_INPUT = (By.CSS_SELECTOR, "#search input[name='search']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "#search button")
    LOGO = (By.CSS_SELECTOR, "#logo")
    FEATURED_PRODUCTS = (By.CSS_SELECTOR, ".product-thumb")
    CURRENCY_DROPDOWN = (By.CSS_SELECTOR, "#form-currency .dropdown-toggle")
    CURRENCY_EUR = (By.CSS_SELECTOR, "#form-currency a[href*='EUR'], #form-currency button[name='EUR']")
    MY_ACCOUNT = (By.CSS_SELECTOR, "a[title='My Account'], #header .dropdown > a.dropdown-toggle")
    REGISTER_LINK = (By.CSS_SELECTOR, "a[href*='account/register'], a[href*='account.register']")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href*='account/login'], a[href*='account.login']")
    CART_BUTTON = (By.CSS_SELECTOR, "#header-cart button")
    CART_TOTAL = (By.CSS_SELECTOR, "#header-cart .dropdown-toggle, #cart-total")

    def open_home(self):
        return self.open("")

    def search(self, query):
        """Ввести запрос и нажать кнопку поиска."""
        self.type(self.SEARCH_INPUT, query)
        self.click(self.SEARCH_BUTTON)

    def featured_count(self):
        return len(self.find_all(self.FEATURED_PRODUCTS))

    def open_my_account_menu(self):
        self.click(self.MY_ACCOUNT)

    def go_to_register(self):
        self.open_my_account_menu()
        self.click(self.REGISTER_LINK)

    def go_to_login(self):
        self.open_my_account_menu()
        self.click(self.LOGIN_LINK)

    def cart_label(self):
        return self.text_of(self.CART_TOTAL)
