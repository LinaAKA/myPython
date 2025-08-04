from sephora_testing.tests_sephora.globals import PRODUCT_TO_FIND_1, PRODUCT_TO_FIND_2


class TestResultPage():

    def test_verify_prices_sephora_1(self,setup_sephora):
        page,main_page,result_page,product_page  = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_1)
        result_page.verify_product_prices_sephora()

    def test_for_clicking_on_sephora_logo_1(self,setup_sephora):
        page,main_page,result_page,product_page = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_1)
        result_page.click_on_sephora_logo()

    def test_verify_prices_sephora_2(self,setup_sephora):
        page,main_page,result_page,product_page  = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_2)
        result_page.verify_product_prices_sephora()

    def test_for_clicking_on_sephora_logo_2(self,setup_sephora):
        page,main_page,result_page,product_page = setup_sephora
        main_page.close_location_popup()
        main_page.search_for_products(PRODUCT_TO_FIND_2)
        result_page.click_on_sephora_logo()