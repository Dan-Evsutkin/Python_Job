from selenium.webdriver.common.by import By

class Login:
    def __init__(self, browser):
        self._driver = browser
        self._driver.get('https://www.saucedemo.com/')
        self._driver.maximize_window()
        self._driver.implicitly_wait(4)

    def user_name(self, name):
        self._driver.find_element(By.CSS_SELECTOR, '#user-name') \
        .send_keys(name)
    
    def password(self, passw):
        self._driver.find_element(By.CSS_SELECTOR, '#password') \
        .send_keys(passw)

    def bt_log(self):
        self._driver.find_element(By.CSS_SELECTOR,'#login-button') \
        .click()

class Main_Shop:
    def __init__(self, browser):
        self._driver = browser

    def add(self):
        self._driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-backpack') \
        .click()
        self._driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-bolt-t-shirt') \
        .click()
        self._driver.find_element(By.CSS_SELECTOR, '#add-to-cart-sauce-labs-onesie') \
        .click()
    
    def go_cart(self):
        self._driver.find_element(By.CSS_SELECTOR, '.shopping_cart_link') \
        .click()
    
class Cart_Page:
    def __init__(self, browser):
        self._driver = browser
    
    def checkout(self):
        self._driver.find_element(By.CSS_SELECTOR, '#checkout') \
        .click()
    
    def first_name(self, first_name):
        self._driver.find_element(By.CSS_SELECTOR, '#first-name') \
        .send_keys(first_name)
    
    def last_name(self, last_name):
        self._driver.find_element(By.CSS_SELECTOR, '#last-name') \
        .send_keys(last_name)
    
    def postal_code(self, postal_code):
        self._driver.find_element(By.CSS_SELECTOR, '#postal-code') \
        .send_keys(postal_code)
    
    def cont(self):
        self._driver.find_element(By.CSS_SELECTOR, '#continue') \
        .click()

    def price(self):
        return self._driver.find_element(By.CSS_SELECTOR, '.summary_total_label').text