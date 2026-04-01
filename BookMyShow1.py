import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class BookMyShow():
    def ChangeLocation(self):
        driver = webdriver.Chrome()
        driver.get("https://in.bookmyshow.com/explore/home/hyderabad")
        driver.maximize_window()
        time.sleep(3)

        # Click the location change (SVG icon)
        driver.find_element(By.XPATH,"(//*[name()='svg'])[3]").click()
        time.sleep(2)

        # Enter "Ongole"
        search_box = driver.find_element(By.ID, "dummy")
        search_box.send_keys("Ongole")
        time.sleep(2)

        # Click the first suggestion for Ongole
        driver.find_element(By.XPATH, "//strong[text()='Ongole']").click()
        time.sleep(3)

        print("✅ Successfully changed location to Ongole!")

tickets = BookMyShow()
tickets.ChangeLocation()
