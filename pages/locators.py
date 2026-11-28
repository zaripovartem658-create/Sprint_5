"""Локаторы элементов интерфейса Stellar Burgers."""
from selenium.webdriver.common.by import By


class MainPageLocators:
    # Главная страница: переход к авторизации.
    LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")

    # Верхняя навигация: переход в личный кабинет.
    PERSONAL_ACCOUNT_LINK = (
        By.XPATH,
        "//*[self::a or self::button][contains(., 'Личный Кабинет')]",
    )

    # Логотип Stellar Burgers: возврат на главную страницу.
    LOGO = (By.CSS_SELECTOR, "a[href='/']")

    # Верхняя навигация: возврат в конструктор.
    CONSTRUCTOR_LINK = (
        By.XPATH,
        "//*[self::a or self::button][contains(., 'Конструктор')]",
    )

    # Заголовок страницы конструктора.
    CONSTRUCTOR_HEADING = (
        By.XPATH,
        "//*[contains(., 'Соберите бургер') and (self::h1 or self::h2)]",
    )


class AuthLocators:
    # Поле имени: атрибут input плюс подпись его контейнера.
    NAME_INPUT = (
        By.XPATH,
        "//div[contains(@class,'input')][.//label[normalize-space()='Имя']]"
        "/input[@name='name']",
    )

    # Поле email: на стенде оно тоже имеет name='name', поэтому используем подпись контейнера.
    EMAIL_INPUT = (
        By.XPATH,
        "//div[contains(@class,'input')][.//label[normalize-space()='Email']]"
        "/input[@name='name']",
    )

    # Поле пароля формы.
    PASSWORD_INPUT = (
        By.XPATH,
        "//input[@type='password' or @name='password' or @id='password']",
    )

    # Кнопка подтверждения регистрации.
    REGISTER_BUTTON = (By.XPATH, "//button[contains(., 'Зарегистрироваться')]")

    # Кнопка отправки формы входа.
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//form//button[normalize-space()='Войти']")

    # Ссылка с формы входа на регистрацию.
    REGISTER_LINK = (By.XPATH, "//a[contains(., 'Зарегистрироваться')]")

    # Ссылка на форму входа с экранов регистрации и восстановления пароля.
    LOGIN_LINK = (By.XPATH, "//a[contains(., 'Войти')]")

    # Ссылка на восстановление пароля.
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(., 'Восстановить пароль')]")

    # Сообщение приложения о коротком или некорректном пароле.
    PASSWORD_ERROR = (
        By.XPATH,
        "//*[contains(., 'Некорректный пароль') or contains(., 'пароль')]"
        "[contains(@class, 'input__error') or contains(@class, 'error')]",
    )

    # Кнопка завершения пользовательской сессии.
    LOGOUT_BUTTON = (
        By.XPATH,
        "//button[contains(., 'Выход') or contains(., 'Выйти')]",
    )


class ConstructorLocators:
    # Вкладка с булками.
    BUNS_TAB = (By.XPATH, "//*[self::div or self::span][normalize-space()='Булки']")

    # Вкладка с соусами.
    SAUCES_TAB = (By.XPATH, "//*[self::div or self::span][normalize-space()='Соусы']")

    # Вкладка с начинками.
    FILLINGS_TAB = (By.XPATH, "//*[self::div or self::span][normalize-space()='Начинки']")

    # Активная вкладка конструктора.
    ACTIVE_TAB = (By.XPATH, "//*[contains(@class, 'tab_tab_type_current')]")

    # Заголовок раздела булок.
    BUNS_SECTION = (By.XPATH, "//*[contains(., 'Булки') and (self::h2 or self::h3)]")

    # Заголовок раздела соусов.
    SAUCES_SECTION = (By.XPATH, "//*[contains(., 'Соусы') and (self::h2 or self::h3)]")

    # Заголовок раздела начинок.
    FILLINGS_SECTION = (By.XPATH, "//*[contains(., 'Начинки') and (self::h2 or self::h3)]")
