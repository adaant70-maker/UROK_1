from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class SlowCalculatorPage:
    """Page Object для калькулятора с задержкой"""
    
    # Локаторы
    DELAY_INPUT = (By.ID, "delay")
    RESULT_SCREEN = (By.CLASS_NAME, "screen")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)  # Ждём результат до 60 секунд
        
    def open(self):
        """Открыть страницу калькулятора"""
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
        
    def set_delay(self, seconds: int):
        """Установить задержку в секундах"""
        delay_input = self.driver.find_element(*self.DELAY_INPUT)
        delay_input.clear()
        delay_input.send_keys(str(seconds))
        
    def press_button(self, text: str):
        """Нажать кнопку калькулятора по её тексту"""
        button_locator = (By.XPATH, f"//span[text()='{text}']")
        button = self.driver.find_element(*button_locator)
        button.click()
        
    def get_result(self) -> str:
        """Получить текст результата"""
        result = self.driver.find_element(*self.RESULT_SCREEN)
        return result.text
        
    def wait_for_result(self, expected_result: str) -> bool:
        """
        Ожидать, пока результат не станет равен ожидаемому значению
        Возвращает True, если результат появился, иначе False
        """
        try:
            self.wait.until(
                EC.text_to_be_present_in_element(self.RESULT_SCREEN, expected_result)
            )
            return True
        except TimeoutException:
            return False