
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Локаторы - это просто адреса элементов
        self._delay = (By.CSS_SELECTOR, "#delay")
        self._screen = (By.CSS_SELECTOR, ".screen") # Исправлено: .screen вместо #result

    def set_delay(self, seconds):
        el = self.wait.until(EC.visibility_of_element_located(self._delay))
        el.clear()
        el.send_keys(str(seconds))

    def _click_text(self, text):
        # Универсальный клик по тексту кнопки
        locator = (By.XPATH, f"//span[contains(normalize-space(), '{text}')]")
        btn = self.wait.until(EC.element_to_be_clickable(locator))
        btn.click()

    def click_digit(self, digit): self._click_text(str(digit))
    def click_operator(self, op): self._click_text(op)
    def click_equals(self): self._click_text("=")

    def get_result(self):
                
        el = self.wait.until(EC.visibility_of_element_located(self._screen))

        def result_is_ready(driver): 
            
            current_text = el.text.strip()
            
            if not current_text:
                return False
            
            operators = ['+', '-', '*', '/', '=']
            
            if any(op in current_text for op in operators):
                return False
            
            return True

        WebDriverWait(self.driver, 60).until(result_is_ready)
        
        return el.text.strip()
