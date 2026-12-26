import pytest
from selenium import webdriver
from login_page import LoginPage
from main_shop_page import MainShopPage
from cart_page import CartPage
from checkout_page import CheckoutPage



@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_saucedemo_checkout(driver):
    login_page = LoginPage(driver)
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    shop_page = MainShopPage(driver)
    shop_page.add_item_to_cart("Sauce Labs Backpack")
    shop_page.add_item_to_cart("Sauce Labs Bolt T-Shirt")
    shop_page.add_item_to_cart("Sauce Labs Onesie")
    shop_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_form("Иван", "Иванов", "123456")
    total_price = checkout_page.get_total_price()

    assert total_price == "$58.29"