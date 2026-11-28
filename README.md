# Sprint_5 — автотесты Stellar Burgers

Проект содержит UI-автотесты на Selenium и pytest для учебного сервиса Stellar Burgers.

## Требования

- Python 3.10+
- Google Chrome
- ChromeDriver, совместимый с установленной версией Chrome (Selenium Manager обычно подбирает его автоматически)
- Доступ к интернету для открытия учебного сайта и установки зависимостей

Адрес тестового приложения: https://stellarburgers.education-services.ru/

## Установка в VS Code

1. Открой папку `Sprint_5` в VS Code.
2. Создай виртуальное окружение:

   ```bash
   python -m venv .venv
   ```

3. Активируй его.

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Установи зависимости:

   ```bash
   pip install -r requirements.txt
   ```

## Запуск

Запуск всех тестов в Google Chrome:

```bash
pytest
```

Запуск отдельного набора:

```bash
pytest tests/test_registration.py
pytest tests/test_login.py
pytest tests/test_account.py
pytest tests/test_constructor.py
```

По умолчанию браузер запускается в обычном (не headless) режиме. Каждый тест получает собственный экземпляр браузера; фикстура закрывает его через `driver.quit()` после завершения теста.

## Структура

```text
Sprint_5/
├── pages/
│   ├── __init__.py
│   └── locators.py
├── helpers.py
├── tests/
│   ├── test_registration.py
│   ├── test_login.py
│   ├── test_account.py
│   └── test_constructor.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Что проверяется

- Регистрация с валидными данными и ошибка при коротком пароле.
- Вход через кнопку на главной странице, «Личный Кабинет», форму регистрации и форму восстановления пароля.
- Переход в личный кабинет, возврат в конструктор через кнопку и логотип, выход из аккаунта.
- Переключение разделов «Булки», «Соусы» и «Начинки».

## Примечания

Тесты используют уникальный email формата `имяфамилия59QA_FS_трицифры@домен`, генерируемый для каждого запуска. Вспомогательные функции находятся в корневом модуле `helpers.py`, а все селекторы — в `pages/locators.py`.

Перед отправкой на ревью запусти `pytest` локально. Если интерфейс учебного стенда изменился, актуализируй соответствующие селекторы в `pages/locators.py`. Не коммить реальные пароли, токены или персональные данные.
