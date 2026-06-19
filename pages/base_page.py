"""Базовый класс страницы. Содержит общие действия и явные ожидания."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Родитель всех Page Object-классов проекта."""

    def __init__(self, driver, base_url="http://localhost:8080"):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, 10)

    # --- навигация ---
    def open(self, path=""):
        """Открыть страницу относительно базового адреса."""
        self.driver.get(f"{self.base_url}/{path.lstrip('/')}")
        return self

    # --- ожидания (тема презентации «Ожидания») ---
    def find(self, locator):
        """Дождаться появления элемента в DOM и вернуть его."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        """Дождаться видимости элемента и вернуть его."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Дождаться появления хотя бы одного элемента и вернуть список."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        """Дождаться кликабельности элемента и нажать на него."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        """Очистить поле и ввести текст."""
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)
        return element

    def text_of(self, locator):
        """Получить текст элемента."""
        return self.find_visible(locator).text

    def is_present(self, locator, timeout=5):
        """Проверить, присутствует ли элемент (без падения теста)."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_url_contains(self, fragment, timeout=10):
        """Дождаться, пока в URL появится подстрока."""
        WebDriverWait(self.driver, timeout).until(EC.url_contains(fragment))

    @property
    def title(self):
        return self.driver.title

    @property
    def current_url(self):
        return self.driver.current_url
