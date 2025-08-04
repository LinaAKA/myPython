class mainPage():

    def __init__(self, page):
        self.page = page

    def close_location_popup(self):
        self.page.click('[data-at="modal_close"]')
        click_on_x = self.page.locator("[class='css-191rupl e15t7owz0']").nth(0)
        click_on_x.click()

    def search_for_products(self, search_term):
        search_fields = self.page.locator("[id='site_search_input']")
        search_fields.fill(search_term)
        self.page.keyboard.press("Enter")

    def verify_product_page_success(self, search_term):
        self.page.wait_for_url(f'**/search?keyword={search_term}', timeout=5000)
        assert f'search?keyword={search_term}' in self.page.url, f'URL is not as expected after searching for {search_term}'