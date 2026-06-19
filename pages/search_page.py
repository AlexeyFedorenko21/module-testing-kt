"""Страница результатов поиска товаров."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SearchPage(BasePage):
    PRODUCTS = (By.CSS_SELECTOR, ".product-thumb")
    PRODUCT_TITLES = (
        By.CSS_SELECTOR,
        ".product-thumb .description h4 a, .product-thumb .caption a, .product-thumb h4 a",
    )
    NO_RESULTS = (By.XPATH, "//*[@id='content']//p[contains(text(),'There is no product')]")
    HEADING = (By.CSS_SELECTOR, "#content h1")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "button[formaction*='cart.add'], button[onclick*='cart.add']")

    def products_count(self):
        if self.is_present(self.NO_RESULTS, timeout=3):
            return 0
        return len(self.find_all(self.PRODUCTS))

    def product_names(self):
        return [el.text for el in self.find_all(self.PRODUCT_TITLES)]

    def has_no_results(self):
        return self.is_present(self.NO_RESULTS, timeout=5)

    def add_first_to_cart(self):
        button = self.find_all(self.ADD_TO_CART_BUTTONS)[0]
        # прокручиваем к кнопке и кликаем через JS:
        # обычный клик перехватывает футер/всплывающие элементы
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", button)
        self.driver.execute_script("arguments[0].click();", button)
