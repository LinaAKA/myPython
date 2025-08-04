import pytest
from playwright.sync_api import sync_playwright

from sephora_testing.pages_sephora.main_page import mainPage
from sephora_testing.pages_sephora.product_page import productPage
from sephora_testing.pages_sephora.result_page import resultPage
from sephora_testing.tests_sephora.globals import URL


@pytest.fixture()
def setup_sephora():
    print("### Test start ###")


    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL)


        main_page = mainPage(page)
        result_page = resultPage(page)
        product_page = productPage(page)

        yield page,main_page,result_page,product_page
        page.close()
        browser.close()
        print("### Test end ###")