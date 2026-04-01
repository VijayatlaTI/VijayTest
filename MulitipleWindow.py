import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


class DemoMultipleWindow():
    def demo_window(self):
        driver = webdriver.Chrome()
        driver.get("https://www.zomato.com/")
        driver.maximize_window()
        time.sleep(10)
        partent_handle = driver.current_window_handle
        print(partent_handle)
        driver.find_element(By.XPATH,"//div[@class='relative flex h-screen min-h-max w-full flex-col items-center justify-end bg-black bg-cover bg-center']//a[2]//div[1]//img[1]").click()
        all_handles = driver.window_handles
        print(all_handles)
        for handle in all_handles:
            if handle != partent_handle:
                driver.switch_to.window(handle) 

                time.sleep(5)
                two_clicks = driver.find_element(By.XPATH,"//picture[@id='ember3']")
                time.sleep(5)
                actions = ActionChains(driver)
                actions.double_click(two_clicks).perform()
                time.sleep(10)
                driver.close()


DMW = DemoMultipleWindow()
DMW.demo_window()



#https://www.w3schools.com/jS/tryit.asp?filename=tryjs_prompt