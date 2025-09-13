from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Setup Edge options for Guest mode
edge_options = Options()
edge_options.add_argument("--guest")

# Setup Edge WebDriver
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

try:
    wait = WebDriverWait(driver, 10)

    # Open Bing homepage
    driver.get("https://www.bing.com")
    print("Page title is:", driver.title)

    # Find search box and type "hello there"
    search_box = wait.until(EC.presence_of_element_located((By.ID, "sb_form_q")))
    search_box.send_keys("hello there")
    search_box.send_keys(Keys.RETURN)  # Submit search with Enter key

    # Wait for search results to load
    wait.until(EC.presence_of_element_located((By.ID, "b_results")))
    print("Search results loaded.")

    # Click the "Images" tab at the top
    images_tab = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Images")))
    images_tab.click()

    # Wait for images page to load
    wait.until(EC.presence_of_element_located((By.ID, "b_content")))
    print("Navigated to Images tab successfully!")

    # Optional: wait a few seconds so you can see the result before closing
    time.sleep(5)

except Exception as e:
    print("Error:", e)

finally:
    driver.quit()
