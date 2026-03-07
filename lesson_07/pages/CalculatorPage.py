from selenium.webdriver.common.by import By


class CalculatorPage:
    def __init__(self, browser):
        self._driver = browser
        self._driver.get('https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html')
        self._driver.maximize_window()
        self._driver.implicitly_wait(4)

    def delay_wait(self, time):
        self._driver.find_element(By.CSS_SELECTOR, '#delay') \
            .clear()
        self._driver.find_element(By.CSS_SELECTOR, '#delay') \
            .send_keys(time)

    def set_butt(self, *butts):
        for butt in butts:
            xpath = f"//span[text()='{butt}']"
            self._driver.find_element(By.XPATH, xpath).click()

    def get_result(self, wait_result):
        self._driver.implicitly_wait(wait_result)
        return self._driver.find_element(By.XPATH, "//div[text()='15']").text
