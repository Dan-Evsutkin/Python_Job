from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
    )
driver.maximize_window()

driver.get('http://uitestingplayground.com/ajax')
blue_bt = driver.find_element(By.CSS_SELECTOR, 'button.btn')
blue_bt.click()
driver.implicitly_wait(16)
green_bt = driver.find_element(By.CSS_SELECTOR, 'p.bg-success')
print(green_bt.text)
driver.quit()
