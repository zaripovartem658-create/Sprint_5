"""Общие фикстуры pytest."""
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """Создаёт отдельный Chrome для теста и гарантированно закрывает его."""
    options = Options()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(2)
    try:
        yield browser
    finally:
        browser.quit()
