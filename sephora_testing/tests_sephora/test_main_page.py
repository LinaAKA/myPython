from sephora_testing.tests_sephora.globals import PRODUCT_TO_FIND_1, PRODUCT_TO_FIND_2


class TestMainPage():

    def test_search_for_sephora_products_1(self, setup_sephora):
        page, main_page, result_page, product_page = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_1)
        main_page.verify_product_page_success(PRODUCT_TO_FIND_1)

    def test_search_for_sephora_products_2(self, setup_sephora):
        page, main_page, result_page, product_page = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_2)
        main_page.verify_product_page_success(PRODUCT_TO_FIND_2)