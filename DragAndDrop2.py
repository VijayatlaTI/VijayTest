from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Setup Chrome
driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://www.globalsqa.com/demo-site/draganddrop/#Accepted%20Elements")

    # Wait for iframe and switch to it
    wait = WebDriverWait(driver, 10)
    iframe = wait.until(EC.presence_of_element_located((By.XPATH, "//iframe[contains(@class, 'demo-frame')]")))
    driver.switch_to.frame(iframe)

    # Locate draggable element (Accepted element: #draggable)
    source = driver.find_element(By.ID, "draggable")  # this is the green box (Accepted Element)
    # Locate droppable area
    target = driver.find_element(By.ID, "droppable")

    # Perform drag and drop
    actions = ActionChains(driver)
    actions.drag_and_drop(source, target).perform()

    print("Drag and drop successful!")
    time.sleep(3)

finally:
    driver.quit()



