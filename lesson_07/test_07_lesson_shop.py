from selenium import webdriver
from pages.ShopPage import Login
from pages.ShopPage import Main_Shop
from pages.ShopPage import Cart_Page
from time import sleep

def test_shop():
    browser = webdriver.Firefox()
    log_shop = Login(browser)
    log_shop.user_name('standard_user')
    log_shop.password('secret_sauce')
    log_shop.bt_log()
    main_pg = Main_Shop(browser)
    main_pg.add()
    main_pg.go_cart()
    cart_pg = Cart_Page(browser)
    cart_pg.checkout()
    cart_pg.first_name('Даниил')
    cart_pg.last_name('Евсюткин')
    cart_pg.postal_code('188361')
    cart_pg.cont()
    get_price = cart_pg.price()
    price = 'Total: $58.29'
    assert get_price == price
    sleep(2)
    browser.quit()