
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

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
        """
        Добавляет товар в корзину по его названию
        """
        try:
            # Находим все карточки товаров
            items = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
            print(f"[DEBUG] Найдено карточек товаров: {len(items)}")
            
            for idx, item in enumerate(items):
                try:
                    # Используем правильный класс для названия товара
                    name_el = item.find_element(By.CLASS_NAME, "inventory_item_name")
                    clean_text = name_el.text.strip()
                    clean_text = " ".join(clean_text.split())
                    
                    print(f"[DEBUG] Проверяем товар #{idx}: '{clean_text}'")
                    
                    if clean_text == item_name:
                        # Формируем slug для data-test атрибута
                        slug = clean_text.lower().replace(" ", "-")
                        add_btn_locator = (By.CSS_SELECTOR, f'button[data-test="add-to-cart-{slug}"]')
                        remove_btn_locator = (By.CSS_SELECTOR, f'button[data-test="remove-{slug}"]')
                        
                        # Проверяем, не добавлен ли уже товар
                        if self.is_element_present(*remove_btn_locator):
                            print(f"[INFO] Товар '{item_name}' уже в корзине. Пропускаем.")
                            return True
                        
                        # Ищем кнопку добавления внутри карточки товара
                        try:
                            add_button = item.find_element(By.CSS_SELECTOR, f'button[data-test="add-to-cart-{slug}"]')
                            time.sleep(0.5)  # Небольшая задержка перед кликом
                            add_button.click()
                            
                            # Ждем появления кнопки Remove как подтверждения
                            self.wait.until(EC.presence_of_element_located(remove_btn_locator))
                            print(f"[OK] Товар '{item_name}' успешно добавлен в корзину.")
                            return True
                            
                        except Exception as e:
                            print(f"[WARN] Не удалось найти кнопку по data-test: {e}")
                            # Альтернативный способ: ищем любую кнопку в карточке
                            buttons = item.find_elements(By.TAG_NAME, "button")
                            for button in buttons:
                                button_data_test = button.get_attribute("data-test") or ""
                                if "add-to-cart" in button_data_test:
                                    time.sleep(0.5)
                                    button.click()
                                    print(f"[OK] Товар '{item_name}' добавлен через альтернативный метод")
                                    self.wait.until(EC.presence_of_element_located(remove_btn_locator))
                                    return True
                            
                            print(f"[ERROR] Не найдена кнопка добавления для товара '{item_name}'")
                            continue
                            
                except Exception as e:
                    print(f"[WARN] Не удалось обработать товар #{idx}: {str(e)}")
                    continue
            
            # Если товар не найден
            raise Exception(f"Товар '{item_name}' не найден на странице инвентаря!")
            
        except Exception as e:
            print(f"[ERROR] Ошибка при добавлении товара: {str(e)}")
            raise e

    def get_available_items(self):
        """
        Возвращает список доступных товаров на странице
        """
        try:
            items = self.wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
            available_items = []
            
            for item in items:
                try:
                    # Используем правильный класс для названия товара
                    name_el = item.find_element(By.CLASS_NAME, "inventory_item_name")
                    clean_text = name_el.text.strip()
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
            # Находим иконку корзины
            cart_container = self.driver.find_element(By.CLASS_NAME, "shopping_cart_container")
            cart_link = cart_container.find_element(By.CLASS_NAME, "shopping_cart_link")
            
            # Проверяем, что ссылка кликабельна
            self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
            
            # Кликаем
            cart_link.click()
            print("[OK] Переход в корзину выполнен")
            
            # Ждем загрузки страницы корзины (проверяем несколько элементов)
            try:
                self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))
            except:
                # Если cart_list не найден, пробуем другие элементы
                try:
                    self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_contents_container")))
                except:
                    # Проверяем наличие заголовка корзины
                    self.wait.until(EC.presence_of_element_located((By.XPATH, "//span[contains(text(), 'Your Cart')]")))
            
            # Небольшая задержка для стабилизации
            time.sleep(0.5)
            
        except Exception as e:
            print(f"[ERROR] Ошибка при переходе в корзину: {str(e)}")
            raise e

    def get_cart_badge_count(self):
        """
        Возвращает количество товаров в корзине (цифра на бейдже)
        """
        try:
            if self.is_element_present(By.CLASS_NAME, "shopping_cart_badge"):
                return int(self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text)
            return 0
        except Exception:
            return 0

    def open_cart(self):
        """
        Открывает страницу корзины
        """
        cart_link = self.driver.find_element(By.CLASS_NAME, "shopping_cart_container")
        cart_link.click()