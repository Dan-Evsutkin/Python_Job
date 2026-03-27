import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install())
        )
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def test_calc():
    # Настройка окружения
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install())
        )
    driver.implicitly_wait(5)
    driver.maximize_window()
    driver.get(
        'https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html'
        )
    # Настройка времени
    delay = driver.find_element(By.CSS_SELECTOR, '#delay')
    delay.clear()
    delay.send_keys('45')
    # Работа с калькулятором
    driver.find_element(By.XPATH, "//span[text()='7']").click()
    driver.find_element(By.XPATH, "//span[text()='+']").click()
    driver.find_element(By.XPATH, "//span[text()='8']").click()
    driver.find_element(By.XPATH, "//span[text()='=']").click()
    driver.implicitly_wait(45)
    result_text = driver.find_element(By.XPATH, "//div[text()='15']").text
    assert result_text == "15", (
        f"Expected result to be '15' but got '{result_text}'"
        )
    driver.quit()
