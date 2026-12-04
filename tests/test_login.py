"""Проверки входа через предусмотренные точки интерфейса."""
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from helpers import BASE_URL, register_user, wait_click, wait_visible
from pages.locators import AuthLocators, MainPageLocators


class TestLogin:
    """Проверки переходов на форму входа и успешной авторизации."""

    @pytest.mark.parametrize(
        "page_url, entry_locator",
        [
            pytest.param(BASE_URL, MainPageLocators.LOGIN_BUTTON, id="main-page"),
            pytest.param(BASE_URL, MainPageLocators.PERSONAL_ACCOUNT_LINK, id="personal-account"),
            pytest.param(BASE_URL + "register", AuthLocators.LOGIN_LINK, id="registration-form"),
            pytest.param(BASE_URL + "forgot-password", AuthLocators.LOGIN_LINK, id="forgot-password-form"),
        ],
    )
    def test_login_from_different_entry_points(self, driver, page_url, entry_locator):
        email, password = register_user(driver)

        driver.get(page_url)
        wait_click(driver, entry_locator).click()
        wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(email)
        wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys(password)
        wait_click(driver, AuthLocators.LOGIN_SUBMIT_BUTTON).click()

        WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL))
        assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")
