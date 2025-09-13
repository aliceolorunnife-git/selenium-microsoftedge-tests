from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service)

driver.get("https://www.bing.com")
print("Page title is:", driver.title)

search_bar = driver.find_element(By.ID, "sb_form_q")
search_bar.send_keys("hello there")

try:
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "b_footer"))
    )
    print("Footer text is:", element.text)
except TimeoutException:
    print("Element with ID 'b_footer' was not found on the page.")

time.sleep(5)
driver.quit()
