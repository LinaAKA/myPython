from sephora_testing.tests_sephora.globals import PRODUCT_TO_FIND_1, PRODUCT_TO_FIND_2


class TestProductPage():

    def test_for_sephora_results_1(self, setup_sephora):
        page,main_page,result_page,product_page  = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_1)
        product_page.verify_product_results_count(PRODUCT_TO_FIND_1)

    def test_for_sephora_results_2(self, setup_sephora):
        page,main_page,result_page,product_page  = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_2)
        product_page.verify_product_results_count(PRODUCT_TO_FIND_2)