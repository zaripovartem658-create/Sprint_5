"""Проверки регистрации."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.locators import AuthLocators
from tests.helpers import BASE_URL, generate_login, generate_password, wait_visible, wait_click


def test_successful_registration(driver):
    """Успешная регистрация с непустым именем, валидным email и паролем."""
    driver.get(BASE_URL + "register")
    wait_visible(driver, AuthLocators.NAME_INPUT).send_keys("Тестовый пользователь")
    wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(generate_login())
    wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys(generate_password())
    wait_click(driver, AuthLocators.REGISTER_BUTTON).click()

    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(AuthLocators.LOGIN_SUBMIT_BUTTON)
    )
    assert "/login" in driver.current_url


def test_registration_rejects_short_password(driver):
    """При пароле короче шести символов приложение показывает ошибку."""
    driver.get(BASE_URL + "register")
    wait_visible(driver, AuthLocators.NAME_INPUT).send_keys("Тест")
    wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(generate_login())
    wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys("12345")
    wait_click(driver, AuthLocators.REGISTER_BUTTON).click()

    error = wait_visible(driver, AuthLocators.PASSWORD_ERROR)
    assert error.is_displayed()
