from selenium.webdriver.common.by import By

class LoginPage:
    def __init__ (self , driver):
        self._driver = driver
        self._driver.get ("https://www.saucedemo.com/")

    def enter_username (self , username):
        self._driver.find_element(By.ID,"user-name").send_keys(username)


    def enter_password (self , password):
        self._driver.find_element (By.ID,"password").send_keys(password)

    def click_login(self):
        self._driver.find_element (By.ID, "login-button").click()



    