"""
Модуль содержит классы Page Object для интернет-магазина Saucedemo.
"""

from selenium.webdriver.common.by import By
import allure


class Login:
    """
    Класс Page Object для страницы авторизации.
    Содержит методы для входа в систему.
    """
    
    def __init__(self, browser):
        """
        Инициализация страницы авторизации.
        
        Args:
            browser: Экземпляр веб-драйвера (Selenium WebDriver)
        """
        self._driver = browser
        self._driver.get('https://www.saucedemo.com/')
        self._driver.maximize_window()
        self._driver.implicitly_wait(4)

    @allure.step("Ввести имя пользователя: {name}")
    def user_name(self, name: str) -> None:
        """
        Вводит имя пользователя в поле логина.
        
        Args:
            name: Имя пользователя (тип: str)
            
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#user-name') \
            .send_keys(name)
    
    @allure.step("Ввести пароль")
    def password(self, passw: str) -> None:
        """
        Вводит пароль в поле пароля.
        
        Args:
            passw: Пароль пользователя (тип: str)
            
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#password') \
            .send_keys(passw)

    @allure.step("Нажать кнопку входа")
    def bt_log(self) -> None:
        """
        Нажимает кнопку входа в систему.
        
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#login-button') \
            .click()


class Main_Shop:
    """
    Класс Page Object для главной страницы магазина.
    Содержит методы для работы с каталогом товаров.
    """
    
    def __init__(self, browser):
        """
        Инициализация главной страницы магазина.
        
        Args:
            browser: Экземпляр веб-драйвера (Selenium WebDriver)
        """
        self._driver = browser

    @allure.step("Добавить товары в корзину")
    def add(self) -> None:
        """
        Добавляет три товара в корзину:
        - Sauce Labs Backpack
        - Sauce Labs Bolt T-Shirt
        - Sauce Labs Onesie
        
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-backpack') \
            .click()
        self._driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-bolt-t-shirt') \
            .click()
        self._driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-onesie') \
            .click()
    
    @allure.step("Перейти в корзину")
    def go_cart(self) -> None:
        """
        Переходит на страницу корзины.
        
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '.shopping_cart_link') \
            .click()
    

class Cart_Page:
    """
    Класс Page Object для страницы корзины и оформления заказа.
    Содержит методы для оформления покупки.
    """
    
    def __init__(self, browser):
        """
        Инициализация страницы корзины.
        
        Args:
            browser: Экземпляр веб-драйвера (Selenium WebDriver)
        """
        self._driver = browser
    
    @allure.step("Нажать кнопку оформления заказа")
    def checkout(self) -> None:
        """
        Нажимает кнопку перехода к оформлению заказа.
        
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#checkout') \
            .click()
    
    @allure.step("Ввести имя: {first_name}")
    def first_name(self, first_name: str) -> None:
        """
        Вводит имя в поле формы оформления заказа.
        
        Args:
            first_name: Имя покупателя (тип: str)
            
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#first-name') \
            .send_keys(first_name)
    
    @allure.step("Ввести фамилию: {last_name}")
    def last_name(self, last_name: str) -> None:
        """
        Вводит фамилию в поле формы оформления заказа.
        
        Args:
            last_name: Фамилия покупателя (тип: str)
            
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#last-name') \
            .send_keys(last_name)
    
    @allure.step("Ввести почтовый индекс: {postal_code}")
    def postal_code(self, postal_code: str) -> None:
        """
        Вводит почтовый индекс в поле формы оформления заказа.
        
        Args:
            postal_code: Почтовый индекс (тип: str)
            
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#postal-code') \
            .send_keys(postal_code)
    
    @allure.step("Нажать кнопку продолжения")
    def cont(self) -> None:
        """
        Нажимает кнопку продолжения оформления заказа.
        
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#continue') \
            .click()

    @allure.step("Получить итоговую сумму")
    def price(self) -> str:
        """
        Получает текст с итоговой суммой заказа.
        
        Returns:
            str: Текст с итоговой суммой (например, 'Total: $58.29')
        """
        return self._driver.find_element(By.CSS_SELECTOR, '.summary_total_label').text