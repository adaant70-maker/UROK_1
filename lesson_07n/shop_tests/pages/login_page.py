from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """Page Object для страницы авторизации"""
    
    # Локаторы
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def open(self):
        """Открыть страницу авторизации"""
        self.driver.get("https://www.saucedemo.com/")
        return self
    
    def login(self, username: str, password: str):
        """Выполнить вход с указанными данными"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)
    
    def enter_username(self, username: str):
        """Ввести имя пользователя"""
        username_field = self.driver.find_element(*self.USERNAME_INPUT)
        username_field.clear()
        username_field.send_keys(username)
        return self
    
    def enter_password(self, password: str):
        """Ввести пароль"""
        password_field = self.driver.find_element(*self.PASSWORD_INPUT)
        password_field.clear()
        password_field.send_keys(password)
        return self
    
    def click_login_button(self):
        """Нажать кнопку входа"""
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        return self
    
    def get_error_message(self) -> str:
        """Получить текст сообщения об ошибке"""
        return self.driver.find_element(*self.ERROR_MESSAGE).text