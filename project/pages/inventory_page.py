from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.item_name_selector = ".inventory_item_name"
        self.cart_link = (By.ID, "shopping_cart_container")

    def _get_item_element(self, item_name):
        items = self.driver.find_elements(By.CSS_SELECTOR, self.item_name_selector)
        for item in items:
            if item.text == item_name:
                return item
        raise NoSuchElementException(f"Item not found: {item_name}")

    def _get_add_to_cart_button_for_item(self, item_element):
        # кнопка лежит в родителе карточки товара
        return item_element.find_element(By.XPATH, "..//..//button[contains(@class,'btn_primary')]")

    def add_item_to_cart(self, item_name):
        item = self._get_item_element(item_name)
        add_button = self._get_add_to_cart_button_for_item(item)
        add_button.click()

    def go_to_cart(self):
        self.driver.find_element(*self.cart_link).click()
