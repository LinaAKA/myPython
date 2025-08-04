class productPage():

    def __init__(self, page):
        self.page = page

    def verify_product_results_count(self, search_term):
        result_locator = self.page.locator("p[data-at='number_of_products']")
        result_text = result_locator.inner_text()

        index = result_text.index(' ')
        number_by_index = int(result_text[:index])

        assert number_by_index > 10, f'The product results count is {number_by_index}, and it is less than 10'
        assert search_term in result_text, f'{search_term} not found in search result summary'