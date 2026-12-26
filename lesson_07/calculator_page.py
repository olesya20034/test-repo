from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    def __init__(self, driver):
        self._driver = driver
        self._driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    def set_delay(self, seconds):
        delay_input = WebDriverWait(self._driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#delay"))
        )
        delay_input.clear()
        delay_input.send_keys(str(seconds))

    def click_button(self, value):
        button = self._driver.find_element(By.XPATH, f"//span[text()='{value}']")
        button.click()

    def get_result(self, expected_result, timeout=45):
        WebDriverWait(self._driver, timeout + 5).until(
            EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), str(expected_result))
        )
        return self._driver.find_element(By.CSS_SELECTOR, ".screen").text
