from selenium import webdriver
from pages.CalculatorPage import CalculatorPage

def test_calculator_test():
    browser = webdriver.Chrome()
    calc_page = CalculatorPage(browser)
    calc_page.delay_wait(45)
    calc_page.set_butt('7', '+', '8', '=')
    result = calc_page.get_result(45)
    assert result == '15'
