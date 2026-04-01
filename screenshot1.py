import time
from selenium import webdriver
from selenium.webdriver.common.by import By


class DemoScreenshot():
    def Demo_screen_capture(self):   # self is required
        # ✅ Create Chrome driver object
        driver = webdriver.Chrome()

        # ✅ Open the page
        driver.get("https://in.bookmyshow.com/movies/ongole/they-call-him-og/buytickets/ET00369074/20250925")

        # ✅ Find element
        vijay = driver.find_element(By.XPATH, "//div[@id='20250926']//div[@class='sc-7o7nez-0 ifrISF'][normalize-space()='SEP']")

        # ✅ Save screenshot of element
        vijay.screenshot("test.png")

        # ✅ Click element
        vijay.click()
        

        time.sleep(15)

        # ✅ Close browser
        driver.quit()


# ✅ Correct object creation
DDScreenShot = DemoScreenshot()
DDScreenShot.Demo_screen_capture()
