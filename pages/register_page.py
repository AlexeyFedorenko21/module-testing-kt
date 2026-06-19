"""Страница регистрации нового аккаунта."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RegisterPage(BasePage):
    PATH = "index.php?route=account/register"

    FIRST_NAME = (By.ID, "input-firstname")
    LAST_NAME = (By.ID, "input-lastname")
    EMAIL = (By.ID, "input-email")
    TELEPHONE = (By.ID, "input-telephone")  # есть не во всех версиях OC4
    PASSWORD = (By.ID, "input-password")
    AGREE_CHECKBOX = (By.CSS_SELECTOR, "input[name='agree']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    SUCCESS_HEADING = (By.CSS_SELECTOR, "#content h1")
    ALERT_DANGER = (By.CSS_SELECTOR, ".alert-danger, .text-danger")
    EMAIL_ERROR = (By.CSS_SELECTOR, "#error-email, .invalid-feedback")

    def open_register(self):
        return self.open(self.PATH)

    def register(self, first_name, last_name, email, password, telephone=None):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.EMAIL, email)
        if telephone and self.is_present(self.TELEPHONE, timeout=2):
            self.type(self.TELEPHONE, telephone)
        self.type(self.PASSWORD, password)
        # отмечаем согласие с политикой конфиденциальности
        checkbox = self.find(self.AGREE_CHECKBOX)
        if not checkbox.is_selected():
            self.driver.execute_script("arguments[0].click();", checkbox)
        self.click(self.CONTINUE_BUTTON)

    def success_text(self):
        return self.text_of(self.SUCCESS_HEADING)

    def has_validation_error(self):
        return self.is_present(self.ALERT_DANGER, timeout=5) or self.is_present(
            self.EMAIL_ERROR, timeout=2
        )
