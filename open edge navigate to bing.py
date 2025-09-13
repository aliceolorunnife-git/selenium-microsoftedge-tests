from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options  # ✅ Add this import
import time

# Use Edge in Guest mode (no signed-in account)
edge_options = Options()
edge_options.add_argument("--guest")

# Path to your Edge WebDriver
service = Service(r"C:\Webdrivers\msedgedriver.exe")
driver = webdriver.Edge(service=service, options=edge_options)

# Open Bing
driver.get("https://www.bing.com")
print("Page title is:", driver.title)

time.sleep(5)
driver.quit()
