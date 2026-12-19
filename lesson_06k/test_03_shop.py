import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


def test_shop_purchase():
    driver = webdriver.Firefox()
    driver.maximize_window()

    try:
        driver.get("https://www.saucedemo.com/ ")

        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
        driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie").click()

        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        driver.find_element(By.ID, "checkout").click()

        driver.find_element(By.ID, "first-name").send_keys("Олеся")
        driver.find_element(By.ID, "last-name").send_keys("Савельева")
        driver.find_element(By.ID, "postal-code").send_keys("356240")

        driver.find_element(By.ID, "continue").click()

        total_text = driver.find_element(By.CLASS_NAME, "summary_total_label").text

    
    finally:
     driver.quit()
     
    assert total_text == "Total: $58.29"

   
