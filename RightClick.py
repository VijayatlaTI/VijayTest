from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time



class RightClick():
    def DemoRightClick(self):
        driver = webdriver.Chrome()
        driver.get("https://demo.guru99.com/test/simple_context_menu.html")
        driver.maximize_window()
        time.sleep(5)
        vijay = driver.find_element(By.XPATH,"//span[@class='context-menu-one btn btn-neutral']")
        time.sleep(5)
        actions = ActionChains(driver)
        actions.context_click(vijay).perform()
        time.sleep(5)
        driver.find_element(By.XPATH,"//span[normalize-space()='Edit']").click()
        time.sleep(5)

kumar = RightClick()
kumar.DemoRightClick()

