"""Проверки переключения разделов конструктора."""
import pytest
from selenium.webdriver.support.ui import WebDriverWait

from pages.locators import ConstructorLocators
from tests.helpers import BASE_URL, wait_click


@pytest.mark.parametrize(
    "tab_locator, expected_name",
    [
        (ConstructorLocators.BUNS_TAB, "Булки"),
        (ConstructorLocators.SAUCES_TAB, "Соусы"),
        (ConstructorLocators.FILLINGS_TAB, "Начинки"),
    ],
)
def test_constructor_category_switching(driver, tab_locator, expected_name):
    """Выбранная категория конструктора отображается как активная вкладка."""
    driver.get(BASE_URL)

    # При открытии конструктора вкладка «Булки» уже активна. Чтобы проверить
    # именно переключение на неё, сначала переходим на другую категорию.
    if expected_name == "Булки":
        wait_click(driver, ConstructorLocators.SAUCES_TAB).click()

    tab = wait_click(driver, tab_locator)
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});", tab
    )
    tab.click()

    WebDriverWait(driver, 10).until(
        lambda browser: any(
            expected_name == element.text.strip()
            for element in browser.find_elements(*ConstructorLocators.ACTIVE_TAB)
        )
    )

    active_tabs = driver.find_elements(*ConstructorLocators.ACTIVE_TAB)
    assert any(expected_name == tab.text.strip() for tab in active_tabs)
