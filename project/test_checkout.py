from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout_flow(driver):
    # 1. Открыть сайт
    driver.get("https://www.saucedemo.com/")

    # 2. Авторизоваться
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    # 3. Добавить товары
    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bolt T-Shirt")
    inventory_page.add_item_to_cart("Sauce Labs Onesie")

    # 4. Перейти в корзину
    inventory_page.go_to_cart()

    # 5. Нажать Checkout
    cart_page = CartPage(driver)
    cart_page.checkout()

    # 6. Заполнить форму
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Ivan", "Petrov", "12345")

    # 7. Прочитать итоговую стоимость
    total = checkout_page.get_total_price()

    # 8. Проверить, что сумма равна $58.29
    assert total == "$58.29", f"Ожидалось $58.29, но получено: {total}"
