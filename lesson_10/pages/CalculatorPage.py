"""
Модуль содержит класс Page Object для страницы калькулятора.
"""

from selenium.webdriver.common.by import By
import allure


class CalculatorPage:
    """
    Класс Page Object для страницы калькулятора с задержкой.
    Содержит методы для взаимодействия с элементами калькулятора.
    """
    
    def __init__(self, browser):
        """
        Инициализация страницы калькулятора.
        
        Args:
            browser: Экземпляр веб-драйвера (Selenium WebDriver)
        """
        self._driver = browser
        self._driver.get('https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html')
        self._driver.maximize_window()
        self._driver.implicitly_wait(4)

    @allure.step("Установить задержку: {time} секунд")
    def delay_wait(self, time: int) -> None:
        """
        Устанавливает задержку перед выполнением операций.
        
        Args:
            time: Время задержки в секундах (тип: int)
            
        Returns:
            None
        """
        self._driver.find_element(By.CSS_SELECTOR, '#delay') \
            .clear()
        self._driver.find_element(By.CSS_SELECTOR, '#delay') \
            .send_keys(time)

    @allure.step("Нажать кнопки: {butts}")
    def set_butt(self, *butts: str) -> None:
        """
        Выполняет нажатие на последовательность кнопок калькулятора.
        
        Args:
            *butts: Произвольное количество строковых аргументов с названиями кнопок
                    (например, '7', '+', '8', '=')
                    
        Returns:
            None
        """
        for butt in butts:
            xpath = f"//span[text()='{butt}']"
            self._driver.find_element(By.XPATH, xpath).click()

    @allure.step("Получить результат вычисления с ожиданием {wait_result} секунд")
    def get_result(self, wait_result: int) -> str:
        """
        Получает результат вычисления после ожидания.
        
        Args:
            wait_result: Время ожидания результата в секундах (тип: int)
            
        Returns:
            str: Текстовое значение результата вычисления
        """
        self._driver.implicitly_wait(wait_result)
        return self._driver.find_element(By.XPATH, "//div[text()='15']").text
