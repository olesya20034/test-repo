import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_form_submission():
    driver = webdriver.Edge()
    driver.maximize_window()

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

        fields_data = {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "e-mail": "test@skypro.com",
            "phone": "+7985899998787",
            "zip-code": "",
            "city": "Москва",
            "country": "Россия",
            "job-position": "QA",
            "company": "SkyPro",
        }

        for name, value in fields_data.items():
            driver.find_element(By.NAME, name).send_keys(value)

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#zip-code.alert-danger"))
        )

        zip_code_class = driver.find_element(By.ID, "zip-code").get_attribute("class")
        assert "alert-danger" in zip_code_class

        green_fields = [
            "first-name",
            "last-name",
            "address",
            "e-mail",
            "phone",
            "city",
            "country",
            "job-position",
            "company",
        ]

        for field_id in green_fields:
            field_class = driver.find_element(By.ID, field_id).get_attribute("class")
            assert "alert-success" in field_class

    finally:
        driver.quit()
