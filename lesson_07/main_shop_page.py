from selenium.webdriver.common.by import By

class MainShopPage:
    def __init__(self, driver):
        self._driver = driver

    def add_item_to_cart(self, item_name):
        xpath = f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button"
        self._driver.find_element (By.XPATH , xpath).click()


    def go_to_cart (self):
        self._driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
