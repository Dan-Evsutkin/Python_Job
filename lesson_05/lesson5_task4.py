from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

driver = webdriver.Firefox()
driver.maximize_window()

driver.get('http://the-internet.herokuapp.com/login')
input_name = driver.find_element(By.CSS_SELECTOR, '#username')
input_name.send_keys('tomsmith')
input_password = driver.find_element(By.CSS_SELECTOR, '#password')
input_password.send_keys('SuperSecretPassword!')
press_button = driver.find_element(By.CSS_SELECTOR, 'i.fa')
press_button.click()
finally_word = driver.find_element(By.CSS_SELECTOR, 'div.flash')
print(finally_word.text)
sleep(1)
driver.quit()
