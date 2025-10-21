from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def test_form_submission():
    """Open demo site, fill form, and check success message."""

    # Setup Chrome driver service
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    try:
        # Open the demo form page
        driver.get("https://www.selenium.dev/selenium/web/web-form.html")

        # Fill out the form
        driver.find_element(By.NAME, "my-text").send_keys("QA Test Intern")
        driver.find_element(By.NAME, "my-password").send_keys("password123")

        # Submit the form
        driver.find_element(By.TAG_NAME, "button").click()

        # Wait a moment for message to appear
        time.sleep(2)

        # Verify success message
        message = driver.find_element(By.ID, "message").text
        assert message == "Received!"

    finally:
        driver.quit()
