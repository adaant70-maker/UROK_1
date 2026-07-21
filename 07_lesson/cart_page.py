from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_cart_items(self):
        """
        Возвращает список товаров в корзине
        """
        items = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "cart_item")))
        cart_items = []
        for item in items:
            try:
                name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
                quantity = item.find_element(By.CLASS_NAME, "cart_quantity").text
                price = item.find_element(By.CLASS_NAME, "inventory_item_price").text
                cart_items.append({
                    "name": name,
                    "quantity": quantity,
                    "price": price
                })
            except Exception as e:
                print(f"[WARN] Ошибка при получении данных товара: {str(e)}")
        return cart_items

    def remove_all_items(self):
        """
        Удаляет все товары из корзины
        """
        try:
            remove_buttons = self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "button[data-test='remove-']")))
            for button in remove_buttons:
                button.click()
                time.sleep(0.5)  # Ждем удаления каждого товара
            print("[OK] Все товары удалены из корзины")
        except Exception as e:
            print(f"[ERROR] Ошибка при удалении товаров: {str(e)}")
            raise e

    def get_total(self):
        """
        Возвращает общую сумму в корзине
        """
        total = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "summary_total_value"))).text
        return total