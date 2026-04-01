import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


class DragDrop():
    def DemoDradDrop(self):
        driver = webdriver.Chrome()
        driver.get("https://www.globalsqa.com/demo-site/draganddrop/?utm_source=chatgpt.com#Accepted%20Elements")
        driver.maximize_window()
        time.sleep(5)
        driver.find_element(By.XPATH,"//li[@id='Accepted Elements']").click()
        time.sleep(5)
        driver.switch_to.frame(driver.find_element(By.XPATH,"//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//p"))
        source = driver.find_element(By.ID,"draggable")
        target = driver.find_element(By.ID,"droppable")
        actions = ActionChains(driver)
        actions.click_and_hold(source).move_to_element(target).perform()
        time.sleep(5)

Ddd = DragDrop()
Ddd.DemoDradDrop()