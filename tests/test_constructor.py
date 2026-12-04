"""Проверки переключения разделов конструктора."""
import pytest
from selenium.webdriver.support.ui import WebDriverWait

from helpers import BASE_URL, wait_click
from pages.locators import ConstructorLocators


class TestConstructor:
    """Проверяет выбор вкладок «Булки», «Соусы» и «Начинки»."""

    @pytest.mark.parametrize(
        "tab_sequence, expected_name",
        [
            pytest.param(
                (ConstructorLocators.SAUCES_TAB, ConstructorLocators.BUNS_TAB),
                "Булки",
                id="buns",
            ),
            pytest.param(
                (ConstructorLocators.SAUCES_TAB,),
                "Соусы",
                id="sauces",
            ),
            pytest.param(
                (ConstructorLocators.FILLINGS_TAB,),
                "Начинки",
                id="fillings",
            ),
        ],
    )
    def test_constructor_category_switching(
        self, driver, tab_sequence, expected_name
    ):
        driver.get(BASE_URL)
        for locator in tab_sequence:
            tab = wait_click(driver, locator)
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
