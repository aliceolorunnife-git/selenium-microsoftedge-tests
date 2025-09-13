from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
import time

# Setup Edge browser options (guest mode optional)
edge_options = Options()
edge_options.add_argument("--guest")

# Setup Edge driver service path
service = Service(r"C:\Webdrivers\msedgedriver.exe")

# Initialize driver
driver = webdriver.Edge(service=service, options=edge_options)

try:
    # Open Bing homepage
    driver.get("https://www.bing.com")
    print("Page title:", driver.title)

    # Let the page load
    time.sleep(3)

    # Get all <a> elements (links) on the page
    links = driver.find_elements(By.TAG_NAME, "a")

    print(f"Found {len(links)} links:")

    # Print href attribute of each link
    for link in links:
        href = link.get_attribute("href")
        if href:  # only print if href is not None or empty
            print(href)

finally:
    # Close the browser
    driver.quit()
