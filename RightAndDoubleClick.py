from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time



class Right_DoubleClick():
    def  DemoRightDoubleClick(self):
        driver = webdriver.Chrome()
        driver.get("https://demo.guru99.com/test/simple_context_menu.html")
        driver.maximize_window()
        time.sleep(5)
        vijay = driver.find_element(By.XPATH,"//button[normalize-space()='Double-Click Me To See Alert']")
        time.sleep(5)
        actions = ActionChains(driver)
        actions.double_click(vijay).perform()
        time.sleep(5)


DemoDoubleClick = Right_DoubleClick()
DemoDoubleClick.DemoRightDoubleClick()