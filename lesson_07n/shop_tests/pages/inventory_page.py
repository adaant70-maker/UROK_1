from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    """Page Object для главной страницы магазина (каталог товаров)"""
    
    # Локаторы
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def add_item_to_cart(self, item_name: str):
        """
        Добавить товар в корзину по его названию
        Поддерживаемые названия: 
        - "Sauce Labs Backpack"
        - "Sauce Labs Bolt T-Shirt"
        - "Sauce Labs Onesie"
        - "Sauce Labs Bike Light"
        - "Sauce Labs Fleece Jacket"
        - "Test.allTheThings() T-Shirt (Red)"
        """
        # Формируем ID кнопки добавления на основе названия товара
        item_id = self._get_item_id(item_name)
        add_button = (By.ID, f"add-to-cart-{item_id}")
        self.wait.until(EC.element_to_be_clickable(add_button)).click()
        return self
    
    def _get_item_id(self, item_name: str) -> str:
        """Преобразует название товара в его ID для кнопки"""
        mapping = {
            "Sauce Labs Backpack": "sauce-labs-backpack",
            "Sauce Labs Bolt T-Shirt": "sauce-labs-bolt-t-shirt",
            "Sauce Labs Onesie": "sauce-labs-onesie",
            "Sauce Labs Bike Light": "sauce-labs-bike-light",
            "Sauce Labs Fleece Jacket": "sauce-labs-fleece-jacket",
            "Test.allTheThings() T-Shirt (Red)": "test.allthethings-t-shirt-red"
        }
        return mapping.get(item_name, item_name.lower().replace(" ", "-"))
    
    def get_cart_item_count(self) -> int:
        """Получить количество товаров в корзине"""
        try:
            badge = self.driver.find_element(*self.CART_BADGE)
            return int(badge.text)
        except:
            return 0
    
    def go_to_cart(self):
        """Перейти в корзину"""
        self.driver.find_element(*self.CART_ICON).click()
        from pages.cart_page import CartPage
        return CartPage(self.driver)