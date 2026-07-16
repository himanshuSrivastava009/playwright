from playwright.sync_api import Page
import time

def test_open_google(page):
    page.goto("https://www.saucedemo.com/")
   # time.sleep(50)  # Wait for 50 seconds to observe the page
    
    
import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"login-button\"]").click()
    #time.sleep(10)
    heading = page.locator("//div[@class='app_logo']").inner_text()
    print("------Post Login------","\n",heading)
    
    logo = page.locator("//div[@class='app_logo']")
    expect(logo).to_have_text("Swag Labs")
    
    #page.get_by_text("Swag Labs",exact=True)
    # page.get_by_text("Swag Labs").click()
    # page.goto("https://www.saucedemo.com/checkout-step-one.html")
    # page.locator("[data-test=\"firstName\"]").fill("Himanshu")
    # page.locator("[data-test=\"lastName\"]").fill("Kumar")
    # with page.expect_download() as download_info:
    #     page.locator("[data-test=\"postalCode\"]").fill("560077")
    # download = download_info.value
    # page.goto("https://www.saucedemo.com/inventory.html")
