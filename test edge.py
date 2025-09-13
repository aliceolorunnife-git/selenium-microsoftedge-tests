from selenium import webdriver
from selenium.webdriver.edge.service import Service
import time  # <-- import the time module

# Path to msedgedriver.exe in your 'C:\Webdrivers\' folder
service = Service(r"C:\Webdrivers\msedgedriver.exe")

# Start Microsoft Edge browser with the service
driver = webdriver.Edge(service=service)

#the above is the start of any test being performed in microssoft

# Open Bing homepage
driver.get("https://www.bing.com")

# Print the page title to the console
print("Page title is:", driver.title)

# Wait for 5 seconds before closing the browser
time.sleep(5)

# Close the browser window
driver.quit()
