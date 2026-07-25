import pytest
from pages.slow_calculator_page import SlowCalculatorPage


class TestSlowCalculator:
    """Тесты для калькулятора с задержкой"""
    
    def test_slow_addition(self, calculator_page: SlowCalculatorPage):
        """
        Тест проверяет вычисление 7 + 8 с задержкой 45 секунд
        Ожидаемый результат: 15
        """
        # 1. Устанавливаем задержку 45 секунд
        calculator_page.set_delay(45)
        
        # 2. Выполняем вычисление: 7 + 8 =
        calculator_page.press_button("7")
        calculator_page.press_button("+")
        calculator_page.press_button("8")
        calculator_page.press_button("=")
        
        # 3. Ожидаем результат "15" в течение 45+ секунд
        result_appeared = calculator_page.wait_for_result("15")
        
        # 4. Проверяем, что результат появился
        assert result_appeared, "Результат '15' не появился на экране в течение 45 секунд"
        
        # Дополнительная проверка: убеждаемся, что результат именно 15
        actual_result = calculator_page.get_result()
        assert actual_result == "15", f"Ожидался результат '15', получен '{actual_result}'"