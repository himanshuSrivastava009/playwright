#from playwright.sync_api import Page
#from pytest_playwright.pytest_playwright import playwright

import playwright
import time
from playwright.sync_api import sync_playwright
playwright = sync_playwright().start()

browser = playwright.chromium.launch(headless=False)
context = browser.new_context()
page = context.new_page()

page.goto("https://www.saucedemo.com/")

time.sleep(10)

page2 = context.new_page()
page2.goto("https://www.amazon.com/")
time.sleep(10)

titel1 = page.title()
titel2 = page2.title()

print ("Title of first page: ", titel1)
time.sleep(5)  # Wait for 5 seconds to observe the page

print ("Title of second page: ", titel2)    

time.sleep(5)  # Wait for 5 seconds to observe the page

browser.close()# Wait for 5 seconds to observe the page
playwright.stop()




