from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

# Setup ChromeDriver
service = Service("/usr/bin/chromedriver")
options = webdriver.ChromeOptions()
options.add_argument("--headless")  # required for GCP (no GUI)
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=service, options=options)

# Open Google
driver.get("https://www.google.com")
print("Page title:", driver.title)

# Find search box and search for 'Python Selenium tutorial'
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Python Selenium tutorial")
search_box.send_keys(Keys.RETURN)

time.sleep(2)  # wait for results to load

# Print the titles of search results
results = driver.find_elements(By.CSS_SELECTOR, "h3")
for i, result in enumerate(results[:5]):  # top 5 results
    print(f"{i+1}. {result.text}")

# ✅ Validate at least one result contains 'Selenium'
if any("Selenium" in result.text for result in results[:5]):
    print("\n✅ Validation Passed: At least one result contains 'Selenium'")
else:
    print("\n❌ Validation Failed: No result contains 'Selenium'")

driver.quit()

