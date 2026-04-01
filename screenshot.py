import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By



class DemoScreenshot():
    def Demo_screen_capture(self):
        driver = webdriver.Chrome

        driver.get("https://in.bookmyshow.com/movies/ongole/they-call-him-og/buytickets/ET00369074/20250925")
        vijay = driver.find_element(By.XPATH,"//div[@id='20250926']//div[@class='sc-7o7nez-0 ifrISF'][normalize-space()='SEP']")
        vijay.screenshot("test.png")
        vijay.click()
        time.sleep(15)

DDScreenShot = DemoScreenshot()
DDScreenShot.Demo_screen_capture()
