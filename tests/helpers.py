"""Вспомогательные функции для независимого запуска тестов."""
import random
import string

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.locators import MainPageLocators, AuthLocators

BASE_URL = "https://stellarburgers.education-services.ru/"


def wait_click(driver, locator, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(locator)
    )


def wait_visible(driver, locator, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(locator)
    )


def generate_login():
    """Генерирует email в формате имя_фамилия_три цифры@домен."""
    names = ["test", "qa", "student", "burger", "stellar"]
    surnames = ["user", "tester", "student", "runner", "check"]
    number = random.randint(100, 999)
    return f"{random.choice(names)}_{random.choice(surnames)}_{number}@yandex.ru"


def generate_password(length=10):
    """Генерирует пароль длиной не менее шести символов."""
    alphabet = string.ascii_letters + string.digits
    return ''.join(random.choices(alphabet, k=max(6, length)))


def register_user(driver):
    """Создаёт уникального пользователя через интерфейс приложения."""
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
    driver.get(BASE_URL + "login")
    wait_visible(driver, AuthLocators.EMAIL_INPUT).send_keys(email)
    wait_visible(driver, AuthLocators.PASSWORD_INPUT).send_keys(password)
    wait_click(driver, AuthLocators.LOGIN_SUBMIT_BUTTON).click()
    # Ждём завершения авторизации и возврата на главную страницу.
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.support.ui import WebDriverWait

    WebDriverWait(driver, 15).until(EC.url_to_be(BASE_URL))
    wait_click(driver, MainPageLocators.PERSONAL_ACCOUNT_LINK)
