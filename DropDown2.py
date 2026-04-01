import time
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By


class DemoDropDown():
    def DropDownClass(self):
        # ✅ Correct way to start Chrome
        driver = webdriver.Chrome()  
        # If you want to use ChromeDriverManager:
        # driver = webdriver.Chrome(ChromeDriverManager().install())

        driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/?utm_source=chatgpt.com")
        driver.maximize_window()

        # Locate the dropdown
        dropdown = driver.find_element(By.XPATH, "//select")

        # Create Select object
        dd = Select(dropdown)

        # Select India by value (value="IND")
        dd.select_by_value("IND")
        time.sleep(5)

        driver.quit()  # ✅ close browser


dddemo = DemoDropDown()
dddemo.DropDownClass()
