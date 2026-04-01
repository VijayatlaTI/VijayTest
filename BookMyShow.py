import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys



class BookMyShow():
    def ChangeLocation(self):
        driver = webdriver.Chrome()
        driver.get("https://in.bookmyshow.com/explore/home/hyderabad")
        driver.maximize_window()
        time.sleep(4)
        driver.find_element(By.XPATH,"(//*[name()='svg'])[3]").click()
        time.sleep(4)
        driver.find_element(By.XPATH,"//input[@id='dummy']").send_keys("ongole")
        time.sleep(4)
        driver.find_element(By.CLASS_NAME,"sc-5d56x9-0 hIDoFD").click()
        time.sleep(5 )

tickets = BookMyShow()
tickets.ChangeLocation()

        
        
