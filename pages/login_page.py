"""Страница авторизации."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "index.php?route=account/login"

    EMAIL = (By.ID, "input-email")
    PASSWORD = (By.ID, "input-password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ALERT_DANGER = (By.CSS_SELECTOR, ".alert-danger")

    def open_login(self):
        return self.open(self.PATH)

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def has_error(self):
        return self.is_present(self.ALERT_DANGER, timeout=5)
