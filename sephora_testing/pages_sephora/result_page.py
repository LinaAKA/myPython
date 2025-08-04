class resultPage():

    def __init__(self, page):
        self.page = page

    def verify_product_prices_sephora(self):
        price_elements = self.page.query_selector_all("span.css-0")

        for price in price_elements[1:]:
            price_as_str = price.text_content()
            print(price_as_str)
            if "-" in price_as_str:
                parts = price_as_str.split("-")
                price_as_str = parts[1].strip()
            price_as_str = price_as_str.replace("$", "")
            price_as_float = float(price_as_str)
            is_pass = price_as_float < 1000
            assert is_pass, "the Price is more than 1000$"
        print(price_elements)

    def click_on_sephora_logo(self):
        self.page.click('a[aria-label="Sephora Homepage"]')