import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания и закрытия драйвера Firefox"""
    # Настройка опций Firefox
    options = Options()
    # Раскомментируйте, если хотите запускать в headless режиме
    # options.add_argument("--headless")
    
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def login_page(driver):
    """Фикстура для создания объекта страницы авторизации"""
    page = LoginPage(driver)
    page.open()
    return page