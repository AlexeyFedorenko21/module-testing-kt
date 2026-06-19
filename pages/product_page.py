"""Карточка товара."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "#content h1")
    PRICE = (By.CSS_SELECTOR, ".price, #product .price-new, .product-price")
    QUANTITY = (By.ID, "input-quantity")
    ADD_TO_CART = (By.ID, "button-cart")
    ALERT_SUCCESS = (By.CSS_SELECTOR, ".alert-success, #alert .alert")

    def heading(self):
        return self.text_of(self.HEADING)

    def set_quantity(self, value):
        self.type(self.QUANTITY, str(value))

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)

    def success_message(self):
        return self.text_of(self.ALERT_SUCCESS)
