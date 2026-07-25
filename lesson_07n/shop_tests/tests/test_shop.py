import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestShop:
    """Тесты для интернет-магазина"""
    
    def test_checkout_total(self, login_page: LoginPage):
        """
        Тест проверяет итоговую стоимость заказа.
        Сценарий:
        1. Авторизация как standard_user
        2. Добавление 3 товаров в корзину
        3. Переход в корзину и оформление заказа
        4. Проверка итоговой суммы
        """
        # 1. Авторизация
        inventory_page = login_page.login("standard_user", "secret_sauce")
        
        # 2. Добавление товаров в корзину
        items_to_add = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie"
        ]
        
        for item in items_to_add:
            inventory_page.add_item_to_cart(item)
        
        # Проверка: в корзине должно быть 3 товара
        assert inventory_page.get_cart_item_count() == 3, "Неверное количество товаров в корзине"
        
        # 3. Переход в корзину
        cart_page = inventory_page.go_to_cart()
        
        # Проверка: в корзине 3 товара
        assert cart_page.get_cart_items_count() == 3, "Неверное количество товаров в корзине"
        
        # 4. Нажатие Checkout
        checkout_page = cart_page.click_checkout()
        
        # 5. Заполнение формы данными
        checkout_page.fill_checkout_form(
            first_name="Иван",      # Ваше имя
            last_name="Петров",     # Ваша фамилия
            postal_code="123456"    # Ваш почтовый индекс
        )
        
        # 6. Нажатие Continue
        checkout_page.click_continue()
        
        # 7. Чтение итоговой стоимости
        total = checkout_page.get_total()
        
        # 8. Проверка, что итоговая сумма равна $58.29
        expected_total = 58.29
        assert total == expected_total, f"Ожидалась сумма ${expected_total}, получена ${total}"
        
        # Дополнительные проверки (опционально)
        print(f"Сумма товаров: ${checkout_page.get_item_total()}")
        print(f"Налог: ${checkout_page.get_tax()}")
        print(f"Итого: ${total}")