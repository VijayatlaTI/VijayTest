from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

class DragAndDrop():
    def Demo(self):
        driver = webdriver.Chrome()
        driver.get("https://www.snapdeal.com/products/mobiles?sort=plrty&q=Price%3A56%2C2899%7C")
        driver.maximize_window()
        time.sleep(5)  # wait for page & slider to load

        # Locate the left slider
        LeftSide = driver.find_element(By.XPATH, "//a[contains(@class,'price-slider-scroll left-handle')]")

        # Create action chain
        actions = ActionChains(driver)
        actions.drag_and_drop_by_offset(LeftSide, 50, 0).perform()

        time.sleep(5)
        driver.quit()

kumar = DragAndDrop()
kumar.Demo()
