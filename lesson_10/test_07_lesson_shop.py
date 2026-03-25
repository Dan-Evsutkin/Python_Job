"""
Тестовый модуль для проверки оформления заказа в интернет-магазине.
"""

from selenium import webdriver
from pages.ShopPage import Login
from pages.ShopPage import Main_Shop
from pages.ShopPage import Cart_Page
from time import sleep
import allure


@allure.feature("Интернет-магазин")
@allure.title("Проверка оформления заказа и итоговой суммы")
@allure.description("""
Тест проверяет полный цикл оформления заказа в интернет-магазине:
1. Авторизация пользователя
2. Добавление товаров в корзину
3. Оформление заказа с заполнением персональных данных
4. Проверка итоговой суммы заказа
""")
@allure.severity(allure.severity_level.BLOCKER)
def test_shop():
    """
    Тест оформления заказа с проверкой итоговой суммы.
    
    Шаги:
    1. Открыть страницу авторизации
    2. Ввести учетные данные
    3. Добавить три товара в корзину
    4. Перейти в корзину и оформить заказ
    5. Заполнить форму с персональными данными
    6. Проверить итоговую сумму
    """
    with allure.step("Открыть браузер Firefox и запустить тест"):
        browser = webdriver.Firefox()
    
    with allure.step("Авторизация в системе"):
        with allure.step("Создать объект страницы логина"):
            log_shop = Login(browser)
        
        with allure.step("Ввести имя пользователя 'standard_user'"):
            log_shop.user_name('standard_user')
        
        with allure.step("Ввести пароль 'secret_sauce'"):
            log_shop.password('secret_sauce')
        
        with allure.step("Нажать кнопку входа"):
            log_shop.bt_log()
    
    with allure.step("Работа с каталогом товаров"):
        with allure.step("Создать объект главной страницы"):
            main_pg = Main_Shop(browser)
        
        with allure.step("Добавить товары в корзину"):
            main_pg.add()
        
        with allure.step("Перейти в корзину"):
            main_pg.go_cart()
    
    with allure.step("Оформление заказа"):
        with allure.step("Создать объект страницы корзины"):
            cart_pg = Cart_Page(browser)
        
        with allure.step("Нажать кнопку оформления заказа"):
            cart_pg.checkout()
        
        with allure.step("Заполнить форму доставки"):
            cart_pg.first_name('Даниил')
            cart_pg.last_name('Евсюткин')
            cart_pg.postal_code('188361')
        
        with allure.step("Нажать кнопку продолжения"):
            cart_pg.cont()
    
    with allure.step("Получить итоговую сумму заказа"):
        get_price = cart_pg.price()
        price = 'Total: $58.29'
    
    with allure.step("Проверить итоговую сумму"):
        with allure.step(f"Сравнение суммы: получено '{get_price}', ожидалось '{price}'"):
            assert get_price == price, f"Ожидалась сумма '{price}', получена '{get_price}'"
    
    with allure.step("Завершение теста"):
        sleep(2)
        browser.quit()
