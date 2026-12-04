"""Вспомогательные функции, тестовые данные и шаги авторизации."""
import random
import string

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.locators import AuthLocators

BASE_URL = "https://stellarburgers.education-services.ru/"
COHORT_NUMBER = "59QA_FS"


def wait_click(driver, locator, timeout=15):
    """Возвращает элемент после ожидания кликабельности."""
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )


def wait_visible(driver, locator, timeout=15):
    """Возвращает элемент после ожидания видимости."""
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )


def generate_login():
    """Создаёт email в формате имяфамилия<когорта>_<3 цифры>@домен."""
    first_names = ["test", "qa", "student", "burger", "stellar"]
    surnames = ["user", "tester", "student", "runner", "check"]
    number = random.randint(0, 999)
    return (
        f"{random.choice(first_names)}{random.choice(surnames)}"
        f"{COHORT_NUMBER}_{number:03d}@yandex.ru"
    )


def generate_password(length=10):
    """Генерирует пароль длиной не менее шести символов."""
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choices(alphabet, k=max(6, length)))


def register_user(driver):
    """Создаёт пользователя через форму регистрации."""
    email = generate_login()
    password = generate_password()
    driver.get(BASE_URL + "register")
    wait_visible(driver, AuthLocators.NAME_INPUT).send_keys("Тест")
    wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(email)
    wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys(password)
    wait_click(driver, AuthLocators.REGISTER_BUTTON).click()
    wait_visible(driver, AuthLocators.LOGIN_SUBMIT_BUTTON)
    return email, password


def login_user(driver, email, password):
    """Авторизует пользователя и ждёт возврата на главную страницу."""
    driver.get(BASE_URL + "login")
    wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(email)
    wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys(password)
    wait_click(driver, AuthLocators.LOGIN_SUBMIT_BUTTON).click()
    WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL))
