import pytest
from selenium import webdriver
from pages.slow_calculator_page import SlowCalculatorPage


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания и закрытия драйвера Chrome"""
    # Selenium 4.15.2 сам скачает и установит ChromeDriver
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def calculator_page(driver):
    """Фикстура для создания объекта страницы калькулятора"""
    page = SlowCalculatorPage(driver)
    page.open()
    return page