from selenium.webdriver.common.by import By

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_button = (By.ID, "checkout")
        self.items_in_cart = (By.CLASS_NAME, "cart_item")

    def get_items_count(self):
        return len(self.driver.find_elements(*self.items_in_cart))

    def checkout(self):
        self.driver.find_element(*self.checkout_button).click()
