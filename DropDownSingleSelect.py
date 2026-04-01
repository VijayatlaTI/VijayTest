import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By




class DemoDropDown():
    def DropDownClass(self):

        driver = webdriver.Chrome()
        driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/?utm_source=chatgpt.com")
        driver.maximize_window()
        dropdown = driver.find_element(By.XPATH,"//div[@class='single_tab_div resp-tab-content resp-tab-content-active']//p//select")
        dd = Select(dropdown)
        dd.select_by_value("IND")
        time.sleep(5)
        driver.quit()

dddemo = DemoDropDown()
dddemo.DropDownClass()


