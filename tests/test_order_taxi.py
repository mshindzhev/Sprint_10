import pytest

from page_object.locators.order_taxi_page_locators import OrderTaxiPageLocators
from page_object.pages.order_taxi_page import OrderTaxiPage


class TestOrderTaxi:

    def test_switch_to_tab_optimal(self, driver, build_route):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.switch_to_tab_optimal() == True

    def test_switch_to_tab_mine(self, driver, build_route):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.switch_to_tab_mine() == True

    def test_switch_movement_type_to_drive(self, driver, build_route):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.switch_movement_type_to_drive() == True

    def test_open_order_taxi_form(self, driver, build_route):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.open_order_taxi_form() == True

    @pytest.mark.parametrize('card, pop_up_card', (
            (OrderTaxiPageLocators.CARD_OF_FARE_WORKER, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_WORKER),
            (OrderTaxiPageLocators.CARD_OF_FARE_SLEEPY, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_SLEEPY),
            (OrderTaxiPageLocators.CARD_OF_FARE_VACATION, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_VACATION),
            (OrderTaxiPageLocators.CARD_OF_FARE_TALKATIVE, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_TALKATIVE),
            (OrderTaxiPageLocators.CARD_OF_FARE_COMFORT, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_COMFORT),
            (OrderTaxiPageLocators.CARD_OF_FARE_GLOSSY, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_GLOSSY)
    ))
    def test_open_description_of_rate(self, driver, build_route, card, pop_up_card):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.open_description_of_rate(card, pop_up_card) == True

    def test_visible_block_with_fields(self, driver, build_route):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.visible_block_with_fields() == True

    def test_create_order_taxi(self, driver, build_route):
        order_taxi = OrderTaxiPage(driver)
        assert order_taxi.visible_block_with_fields() == True