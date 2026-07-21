import os
import pytest
from selenium.webdriver.common.service import Service
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

@pytest.fixture
def driver():
    # Получаем путь к папке drivers
    drivers_folder = os.path.join(os.path.dirname(__file__), '..', 'drivers')
    gecko_path = os.path.join(drivers_folder, 'geckodriver.exe')
    
    # Проверяем существование файла
    if not os.path.exists(gecko_path):
        raise FileNotFoundError("Не найден файл geckodriver.exe в папке drivers")
    
    options = Options()
    service = Service(gecko_path)
    
    driver = webdriver.Firefox(
        service=service,
        options=options
    )
    driver.maximize_window()
    yield driver
    driver.quit()
