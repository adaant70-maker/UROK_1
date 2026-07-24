import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage

def test_checkout_flow(driver):
    # 1. Инициализация страниц
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)  # Добавляем страницу корзины
    checkout_page = CheckoutPage (driver)
    # === КРИТИЧЕСКИ ВАЖНО: Сброс состояния ===
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    # Очищаем корзину если она не пуста
    if inventory_page.get_cart_badge_count() > 0:
        inventory_page.go_to_cart()
        cart_page.remove_all_items()
        inventory_page.go_back()

    print("\n--- ЭТАП 1: Авторизация и проверка чистоты корзины ---")
    assert inventory_page.get_cart_badge_count() == 0, "Корзина не пуста перед началом теста!"
    print("[OK] Корзина пуста")

    # 2. Получаем список товаров
    print("\n--- ЭТАП 2: Получение списка товаров ---")
    available_items = inventory_page.get_available_items()
    print(f"Найдено товаров на странице: {len(available_items)}")

    # 3. Товары, которые хотим добавить
    items_to_add = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie"
    ]

    print("\n--- ЭТАП 3: Добавление товаров ---")
    for item in items_to_add:
        try:
            # Проверяем наличие товара в списке доступных
            if item in available_items:
                print(f"\n[DEBUG] Добавляем товар: '{item}'")
                inventory_page.add_item_to_cart(item)
                print(f"[OK] Товар '{item}' добавлен в корзину")
                time.sleep(0.5)
            else:
                print(f"\n[ERROR] Товар '{item}' не найден в списке доступных товаров!")
                raise Exception(f"Товар {item} не найден на странице!")

        except Exception as e:
            print(f"[ERROR] Ошибка при обработке товара '{item}': {str(e)}")
            raise e

    # 4. Проверяем количество товаров в корзине
    print("\n--- ЭТАП 4: Проверка корзины ---")
    inventory_page.go_to_cart()
    cart_items = cart_page.get_cart_items()
    assert len(cart_items) == len(items_to_add), "Количество товаров в корзине не совпадает с ожидаемым"
    print("[OK] Все товары успешно добавлены в корзину")

    checkout_page.fill_form("Диляра","Антонова","422550")
    total = checkout_page.get_total_price()
    assert "58.29" in total