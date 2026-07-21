
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time  # Добавляем импорт модуля time

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_element_present(self, *locator):
        try:
            self.driver.find_element(*locator)
            return True
        except Exception:
            return False


 
   
    def add_item_to_cart(self, item_name):
        items = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
        
        print(f"[DEBUG] Найдено карточек товаров: {len(items)}")
        
        for idx, item in enumerate(items):
            try:
                name_el = item.find_element(By.CLASS_NAME, "inventory_item_label")
                raw_text = name_el.text.strip()
                clean_text = raw_text.split('\n')[0].strip()
                clean_text = " ".join(clean_text.split())
                
                print(f"[DEBUG] Проверяем товар #{idx}: '{clean_text}'")
                
                if clean_text == item_name:
                    
                    slug = clean_text.lower().replace(" ", "-")
                    add_btn_locator = (By.CSS_SELECTOR, f'button[data-test="add-to-cart-{slug}"]')
                    remove_btn_locator = (By.CSS_SELECTOR, f'button[data-test="remove-{slug}"]')
                    
                    if self.is_element_present(*remove_btn_locator):
                        print(f"[INFO] Товар '{item_name}' уже в корзине. Пропускаем.")
                        return True
                    
                    if not self.is_element_present(*add_btn_locator):
                        print(f"[ERROR] Кнопка добавления не найдена для '{item_name}'. Ожидаемый селектор: {add_btn_locator}")
                        buttons = item.find_elements(By.TAG_NAME, "button")
                        button_data = [b.get_attribute('data-test') for b in buttons]
                        print(f"[DEBUG] Кнопки в карточке: {button_data}")
                        continue
                    
                    print(f"[INFO] Найдена кнопка добавления для '{item_name}'. Кликаем...")
                    
                    try:
                        # Добавляем задержку перед кликом
                        time.sleep(0.5)  # Можно увеличить до 1 секунды, если не поможет
                        
                        # Первый способ клика
                        button = self.wait.until(EC.element_to_be_clickable(add_btn_locator))
                        button.click()
                    except Exception as e:
                        print(f"[WARN] Первый способ клика не сработал ({e}), пробуем второй...")
                        try:
                            # Второй способ клика через JS
                            button = self.driver.find_element(*add_btn_locator)
                            self.driver.execute_script("arguments[0].click();", button)
                        except Exception as e:
                            print(f"[WARN] Второй способ клика не сработал ({e}), пробуем третий...")
                            # Третий способ: двойной клик
                            button = self.wait.until(EC.element_to_be_clickable(add_btn_locator))
                            button.click()
                            button.click()
                    
                    # Ждем появления кнопки Remove как подтверждения успеха
                    self.wait.until(EC.presence_of_element_located(remove_btn_locator))
                    print(f"[OK] Товар '{item_name}' успешно добавлен в корзину.")
                    return True
                    
            except Exception as e:
                print(f"[WARN] Не удалось обработать товар #{idx}: {str(e)}")
                continue
        
        raise Exception(f"Товар '{item_name}' не найден на странице инвентаря!")

    def get_available_items(self):
        try:
            items = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
            
            available_items = []
            
            for item in items:
                try:
                    name_el = item.find_element(By.CLASS_NAME, "inventory_item_label")
                    raw_text = name_el.text.strip()
                    # Берем только первую строку текста
                    clean_text = raw_text.split('\n')[0].strip()
                    # Дополнительно очищаем от лишних пробелов
                    clean_text = " ".join(clean_text.split())
                    
                    available_items.append(clean_text)
                    
                    print(f"[DEBUG] Найден товар: '{clean_text}'")
                except Exception as e:
                    print(f"[WARN] Ошибка при получении названия товара: {str(e)}")
            
            return available_items
        
        except Exception as e:
            print(f"[ERROR] Ошибка при получении списка товаров: {str(e)}")
            return []
        
    def go_to_cart(self):
        """
        Переходит в корзину
        """
        try:
            # Находим кнопку корзины
            cart_button = self.wait.until(
                EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
            )
            
            # Кликаем по кнопке
            cart_button.click()
            print("[OK] Переход в корзину выполнен")
            
            # Ждем загрузки страницы корзины
            self.wait.until(
                EC.presence_of_element_located((By.CLASS_NAME, "cart_header"))
            )
            
        except Exception as e:
            print(f"[ERROR] Ошибка при переходе в корзину: {str(e)}")
            raise e

    def get_cart_badge_count(self):
        """Возвращает количество товаров в корзине (цифра на бейдже)"""
        badge = self.driver.find_element(By.CLASS_NAME, "shopping_cart_container")
        # В Swag Labs цифра часто находится внутри span или просто в тексте ссылки
        # Попробуем найти элемент с классом .shopping_cart_badge
        if self.is_element_present(By.CLASS_NAME, "shopping_cart_badge"):
            return int(self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text)
        return 0

    def open_cart(self):
        """Открывает страницу корзины"""
        cart_link = self.driver.find_element(By.CLASS_NAME, "shopping_cart_container")
        cart_link.click()
