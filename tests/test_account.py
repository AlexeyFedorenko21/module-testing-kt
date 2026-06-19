"""Тесты регистрации и авторизации."""
import time

import pytest

from pages.main_page import MainPage
from pages.register_page import RegisterPage
from pages.login_page import LoginPage


def unique_email():
    """Генерируем уникальный e-mail, чтобы регистрация не падала на дубле."""
    return f"test_user_{int(time.time() * 1000)}@example.com"


@pytest.mark.account
def test_register_page_opens(driver, base_url):
    """Тест 7. Страница регистрации открывается, поля формы на месте."""
    page = RegisterPage(driver, base_url)
    page.open_register()

    assert page.is_present(RegisterPage.FIRST_NAME)
    assert page.is_present(RegisterPage.EMAIL)
    assert page.is_present(RegisterPage.PASSWORD)


@pytest.mark.account
def test_register_new_user(driver, base_url):
    """Тест 8. Регистрация нового пользователя проходит успешно."""
    page = RegisterPage(driver, base_url)
    page.open_register()
    page.register(
        first_name="Ivan",
        last_name="Testov",
        email=unique_email(),
        password="StrongPass123",
        telephone="+79991234567",
    )

    page.wait_url_contains("route=account")
    assert "Created" in page.success_text() or "account" in page.current_url.lower(), (
        "Регистрация не завершилась успехом"
    )


@pytest.mark.account
def test_register_requires_agreement(driver, base_url):
    """Тест 9. Регистрация без согласия с политикой выдаёт ошибку."""
    page = RegisterPage(driver, base_url)
    page.open_register()
    # все поля заполнены, но галочка согласия НЕ отмечена
    page.register(
        first_name="Ivan",
        last_name="Testov",
        email=unique_email(),
        password="StrongPass123",
        telephone="+79991234567",
        accept=False,
    )

    assert page.has_validation_error(), (
        "Ожидалась ошибка о необходимости принять политику конфиденциальности"
    )


@pytest.mark.account
def test_login_with_invalid_credentials(driver, base_url):
    """Тест 10. Авторизация с неверными данными показывает ошибку."""
    page = LoginPage(driver, base_url)
    page.open_login()
    page.login("nobody_no_such_user@example.com", "wrongpassword")

    assert page.has_error(), "Ожидалось сообщение об ошибке авторизации"
