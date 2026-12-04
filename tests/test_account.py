"""Проверки личного кабинета и выхода из аккаунта."""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from helpers import BASE_URL, login_user, register_user, wait_click, wait_visible
from pages.locators import AuthLocators, MainPageLocators


class TestAccount:
    """Переходы в личный кабинет, возврат в конструктор и выход."""

    def test_open_personal_account(self, driver):
        email, password = register_user(driver)
        login_user(driver, email, password)
        wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK).click()

        WebDriverWait(driver, 15).until(EC.url_contains("account"))
        assert "account" in driver.current_url

    def test_return_to_constructor_from_account(self, driver):
        email, password = register_user(driver)
        login_user(driver, email, password)
        wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK).click()
        wait_click(driver, MainPageLocators.CONSTRUCTOR_LINK).click()

        WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL))
        assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")

    def test_return_to_constructor_by_logo(self, driver):
        email, password = register_user(driver)
        login_user(driver, email, password)
        wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK).click()
        wait_click(driver, MainPageLocators.LOGO).click()

        WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL))
        assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")

    def test_logout_from_personal_account(self, driver):
        email, password = register_user(driver)
        login_user(driver, email, password)
        wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK).click()
        wait_click(driver, AuthLocators.LOGOUT_BUTTON).click()

        wait_visible(driver, AuthLocators.LOGIN_SUBMIT_BUTTON)
        assert "/login" in driver.current_url
