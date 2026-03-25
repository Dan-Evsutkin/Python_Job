"""
Тестовый модуль для проверки работы калькулятора с задержкой.
"""

from selenium import webdriver
from pages.CalculatorPage import CalculatorPage
import allure


@allure.feature("Калькулятор")
@allure.title("Проверка работы калькулятора с задержкой")
@allure.description("""
Тест проверяет корректность работы калькулятора с установленной задержкой.
Выполняется вычисление: 7 + 8 = 15
Результат сравнивается с ожидаемым значением '15'
""")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator():
    """
    Тест вычисления суммы 7 + 8 на калькуляторе с задержкой 45 секунд.
    
    Шаги:
    1. Открыть страницу калькулятора
    2. Установить задержку 45 секунд
    3. Нажать кнопки 7, +, 8, =
    4. Получить результат
    5. Проверить, что результат равен '15'
    """
    with allure.step("Открыть браузер Chrome и запустить тест"):
        browser = webdriver.Chrome()
        
    with allure.step("Создать объект страницы калькулятора"):
        calc_page = CalculatorPage(browser)
    
    with allure.step("Установить задержку 45 секунд"):
        calc_page.delay_wait(45)
    
    with allure.step("Выполнить вычисление 7 + 8 ="):
        calc_page.set_butt('7', '+', '8', '=')
    
    with allure.step("Получить результат вычисления"):
        result = calc_page.get_result(45)
    
    with allure.step("Проверить, что результат равен '15'"):
        with allure.step("Сравнение полученного и ожидаемого результата"):
            assert result == '15', f"Ожидалось '15', получено '{result}'"
    
    with allure.step("Закрыть браузер"):
        browser.quit()
