import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


class DemoJsPopup():
    def Demo_alerts(self):
        driver = webdriver.Chrome()
        driver.get("https://www.w3schools.com/jS/tryit.asp?filename=tryjs_prompt")
        driver.switch_to.frame("iframeResult")
        time.sleep(5)
        driver.find_element(By.XPATH,"//button[normalize-space()='Try it']").click()
        print(driver.switch_to.alert.send_keys("vijay kuamr reddy"))
        time.sleep(5)
        
        driver.switch_to.alert.accept()
        time.sleep(5)
        


popup = DemoJsPopup()
popup.Demo_alerts()
