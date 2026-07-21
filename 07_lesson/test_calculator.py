import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from calculator_page import CalculatorPage

@pytest.fixture
def driver():
    options = Options()
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_calculator_addition(driver):
    url = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    page = CalculatorPage(driver)

    driver.get(url)

    page.set_delay(45)

    page.click_digit(7)
    page.click_operator("+")
    page.click_digit(8)
    page.click_equals()

    result_text = page.get_result()

    assert page.get_result() == "15"