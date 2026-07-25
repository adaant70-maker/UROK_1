from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """Page Object для страницы корзины"""
    
    # Локаторы
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "[data-test^='remove']")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def get_cart_items_count(self) -> int:
        """Получить количество товаров в корзине"""
        return len(self.driver.find_elements(*self.CART_ITEMS))
    
    def get_item_names(self) -> list:
        """Получить список названий товаров в корзине"""
        items = self.driver.find_elements(*self.ITEM_NAME)
        return [item.text for item in items]
    
    def get_item_prices(self) -> list:
        """Получить список цен товаров в корзине"""
        items = self.driver.find_elements(*self.ITEM_PRICE)
        return [item.text for item in items]
    
    def click_checkout(self):
        """Нажать кнопку Checkout"""
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)
    
    def continue_shopping(self):
        """Вернуться к покупкам"""
        self.driver.find_element(*self.CONTINUE_SHOPPING_BUTTON).click()
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)