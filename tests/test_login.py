"""Проверки входа через все предусмотренные точки входа."""
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.locators import MainPageLocators, AuthLocators
from tests.helpers import (
    BASE_URL, register_user, wait_visible, wait_click
)


@pytest.mark.parametrize(
    "entry_point",
    ["main", "personal_account", "registration_form", "forgot_password_form"],
)
def test_login_from_different_entry_points(driver, entry_point):
    """Пользователь может открыть форму входа из четырёх точек интерфейса."""
    email, password = register_user(driver)

    if entry_point == "main":
        driver.get(BASE_URL)
        wait_click(driver, MainPageLocators.LOGIN_BUTTON).click()
    elif entry_point == "personal_account":
        driver.get(BASE_URL)
        wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK).click()
    elif entry_point == "registration_form":
        driver.get(BASE_URL + "register")
        wait_click(driver, AuthLocators.LOGIN_LINK).click()
    else:
        driver.get(BASE_URL + "forgot-password")
        wait_click(driver, AuthLocators.LOGIN_LINK).click()

    wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(email)
    wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys(password)
    wait_click(driver, AuthLocators.LOGIN_SUBMIT_BUTTON).click()

    WebDriverWait(driver, 15).until(
        EC.url_to_be(BASE_URL)
    )
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")

    # Проверяем не только наличие ссылки (она может быть видна и гостю),
    # но и фактический доступ в личный кабинет после авторизации.
    wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK).click()
    WebDriverWait(driver, 15).until(EC.url_contains("account"))
    assert "account" in driver.current_url
    assert wait_visible(driver, AuthLocators.LOGOUT_BUTTON).is_displayed()
