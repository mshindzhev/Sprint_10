from page_object.pages.order_taxi_page import OrderTaxiPage


class TestOrderTaxi:

    def test_switch_to_tab_optimal(self, driver, build_route):
        switch_to_tab = OrderTaxiPage(driver)
        assert switch_to_tab.switch_to_tab_optimal() == True

    def test_switch_to_tab_mine(self, driver, build_route):
        switch_to_tab = OrderTaxiPage(driver)
        assert switch_to_tab.switch_to_tab_mine() == True

    def test_switch_movement_type_to_drive(self, driver, build_route):
        switch_to_tab = OrderTaxiPage(driver)
        assert switch_to_tab.switch_movement_type_to_drive() == True