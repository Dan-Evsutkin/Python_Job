import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install())
        )
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def test_shop():
    # Настройка окружения
    driver = webdriver.Firefox(
        service=FirefoxService(GeckoDriverManager().install())
        )
    driver.maximize_window()
    driver.get('https://www.saucedemo.com/')
    # Авторизация
    driver.find_element(By.CSS_SELECTOR, '#user-name').send_keys('standard_user')
    driver.find_element(By.CSS_SELECTOR, '#password').send_keys('secret_sauce')
    driver.find_element(By.CSS_SELECTOR, '#login-button').click()
    # Выбор товаров с переходом в корзину
    driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-backpack').click()
    driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-bolt-t-shirt').click()
    driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-onesie').click()
    driver.find_element(By.CSS_SELECTOR, '.shopping_cart_link').click()
    # Checkout и данные
    driver.find_element(By.CSS_SELECTOR, '#checkout').click()
    driver.find_element(By.CSS_SELECTOR, '#first-name').send_keys('Даниил')
    driver.find_element(By.CSS_SELECTOR, '#last-name').send_keys('Евсюткин')
    driver.find_element(By.CSS_SELECTOR, '#postal-code').send_keys('188361')
    driver.find_element(By.CSS_SELECTOR, '#continue').click()
    # Сумма заказа
    total_text = driver.find_element(By.CLASS_NAME, 'summary_total_label').text
    driver.quit()
    expected_total = "Total: $58.29"
    assert total_text == expected_total, (
        f"Expected '{expected_total}', but got '{total_text}'"
        )
