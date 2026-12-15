from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://gitflic.ru/")

        cookie_user_1 = {
            "name": "SESSION",
            "value": "N2YyNWVmZTMtMDhmMy00ZmNkLWFhNDctNTNiYWZkY2JiNzI0",
        }
        driver.add_cookie(cookie_user_1)
        driver.refresh()

        profile_link_1 = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "header a[href^='/user/']"))
        )
        driver.execute_script("arguments[0].click();", profile_link_1)

        wait.until(EC.url_contains("/user/"))
        url_user_1 = driver.current_url

        driver.delete_all_cookies()
        driver.get("https://gitflic.ru/")  # Должно быть get, а не refresh!


        cookie_user_2 = {
            "name": "SESSION",
            "value": "MTM5YTQ4ODUtZDIyMi00NTA0LWI2OTMtNmE1NWE4OGRkNDgz",
        }
        driver.add_cookie(cookie_user_2)
        driver.refresh()

        profile_link_2 = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "header a[href^='/user/']"))
        )
        driver.execute_script("arguments[0].click();", profile_link_2)

        wait.until(EC.url_contains("/user/"))
        url_user_2 = driver.current_url

        assert (
            url_user_1 != url_user_2
        ), f"URL пользователей различаются: {url_user_1}"

    finally:
        driver.quit()
