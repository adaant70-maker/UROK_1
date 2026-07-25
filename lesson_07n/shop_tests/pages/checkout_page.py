from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re


class CheckoutPage:
    """Page Object для страницы оформления заказа"""
    
    # Локаторы
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    FINISH_BUTTON = (By.ID, "finish")
    
    # Локаторы для итоговой информации
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    
    # Локаторы для страницы завершения
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def fill_checkout_form(self, first_name: str, last_name: str, postal_code: str):
        """Заполнить форму оформления заказа"""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
        return self
    
    def enter_first_name(self, first_name: str):
        """Ввести имя"""
        field = self.driver.find_element(*self.FIRST_NAME_INPUT)
        field.clear()
        field.send_keys(first_name)
        return self
    
    def enter_last_name(self, last_name: str):
        """Ввести фамилию"""
        field = self.driver.find_element(*self.LAST_NAME_INPUT)
        field.clear()
        field.send_keys(last_name)
        return self
    
    def enter_postal_code(self, postal_code: str):
        """Ввести почтовый индекс"""
        field = self.driver.find_element(*self.POSTAL_CODE_INPUT)
        field.clear()
        field.send_keys(postal_code)
        return self
    
    def click_continue(self):
        """Нажать кнопку Continue"""
        self.driver.find_element(*self.CONTINUE_BUTTON).click()
        # Ждём появления итоговой информации
        self.wait.until(EC.presence_of_element_located(self.TOTAL))
        return self
    
    def get_item_total(self) -> float:
        """Получить сумму товаров (без налога)"""
        total_text = self.driver.find_element(*self.ITEM_TOTAL).text
        # Извлекаем число из текста "Item total: $58.29"
        price = re.search(r'\$([\d.]+)', total_text)
        return float(price.group(1)) if price else 0.0
    
    def get_tax(self) -> float:
        """Получить сумму налога"""
        tax_text = self.driver.find_element(*self.TAX).text
        # Извлекаем число из текста "Tax: $4.66"
        price = re.search(r'\$([\d.]+)', tax_text)
        return float(price.group(1)) if price else 0.0
    
    def get_total(self) -> float:
        """Получить итоговую стоимость"""
        total_text = self.driver.find_element(*self.TOTAL).text
        # Извлекаем число из текста "Total: $58.29"
        price = re.search(r'\$([\d.]+)', total_text)
        return float(price.group(1)) if price else 0.0
    
    def click_finish(self):
        """Нажать кнопку Finish"""
        self.driver.find_element(*self.FINISH_BUTTON).click()
        self.wait.until(EC.presence_of_element_located(self.COMPLETE_HEADER))
        return self
    
    def get_complete_message(self) -> str:
        """Получить сообщение о завершении заказа"""
        return self.driver.find_element(*self.COMPLETE_HEADER).text