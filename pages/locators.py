"""Локаторы элементов интерфейса Stellar Burgers.

Все селекторы собраны в одном месте, чтобы их было удобно обновлять,
если разметка учебного приложения изменится.
"""
from selenium.webdriver.common.by import By


class MainPageLocators:
    # Главная страница: кнопка перехода к авторизации
    LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")

    # Верхняя навигация: переход в личный кабинет
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//*[self::a or self::button][contains(., 'Личный Кабинет')]")

    # Логотип Stellar Burgers: возврат на главную страницу
    LOGO = (By.CSS_SELECTOR, "a[href='/']")

    # Ссылка/кнопка «Конструктор» в верхней навигации
    CONSTRUCTOR_LINK = (By.XPATH, "//*[self::a or self::button][contains(., 'Конструктор')]")

    # Заголовок/контейнер конструктора
    CONSTRUCTOR_HEADING = (By.XPATH, "//*[contains(., 'Соберите бургер') and (self::h1 or self::h2)]")


class AuthLocators:
    # Поля формы регистрации и авторизации
    NAME_INPUT = (
        By.XPATH,
        "//input[translate(@name,'NAME','name')='name' or contains(translate(@placeholder,'NAME','name'),'name')]"
        " | //label[contains(., 'Имя')]/following::input[1]"
    )
    # Email-поле на стенде может быть размечено type=email, name=email
    # или подписью/placeholder "Email". Не используем общий поиск любого text-input:
    # он может выбрать поле имени или другой элемент формы.
    EMAIL_INPUT = (
        By.XPATH,
        "//input[@type='email' or translate(@name,'EMAIL','email')='email' "
        "or contains(translate(@placeholder,'EMAIL','email'),'email')]"
        " | //label[contains(translate(normalize-space(.),'EMAIL','email'),'email')]/following::input[1]"
        " | //label[contains(translate(normalize-space(.),'EMAIL','email'),'e-mail')]/following::input[1]"
    )
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")

    # Кнопки форм
    REGISTER_BUTTON = (By.XPATH, "//button[contains(., 'Зарегистрироваться')]")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//form//button[normalize-space()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[contains(., 'Зарегистрироваться')]")
    LOGIN_LINK = (By.XPATH, "//a[contains(., 'Войти')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(., 'Восстановить пароль')]")

    # Сообщение об ошибке короткого/некорректного пароля
    PASSWORD_ERROR = (By.XPATH, "//*[contains(., 'Некорректный пароль') or contains(., 'пароль')][contains(@class, 'input__error') or contains(@class, 'error')]")

    # Кнопка выхода из личного кабинета
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(., 'Выход') or contains(., 'Выйти')]")

    # Признак успешной авторизации — ссылка на личный кабинет
    ACCOUNT_LINK_AFTER_LOGIN = (By.XPATH, "//*[self::a or self::button][contains(., 'Личный Кабинет')]")


class ConstructorLocators:
    # Вкладки категорий конструктора
    BUNS_TAB = (By.XPATH, "//*[self::div or self::span][normalize-space()='Булки']")
    SAUCES_TAB = (By.XPATH, "//*[self::div or self::span][normalize-space()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//*[self::div or self::span][normalize-space()='Начинки']")

    # Активная вкладка конструктора
    ACTIVE_TAB = (By.XPATH, "//*[contains(@class, 'tab_tab_type_current')]")

    # Названия категорий/карточек ингредиентов, отображаемых в конструкторе
    BUNS_SECTION = (By.XPATH, "//*[contains(., 'Булки') and (self::h2 or self::h3)]")
    SAUCES_SECTION = (By.XPATH, "//*[contains(., 'Соусы') and (self::h2 or self::h3)]")
    FILLINGS_SECTION = (By.XPATH, "//*[contains(., 'Начинки') and (self::h2 or self::h3)]")
