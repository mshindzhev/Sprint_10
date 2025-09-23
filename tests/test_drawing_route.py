import pytest

import data
from page_object.locators.drawing_route_page_locators import DrawingRoutePageLocators
from page_object.pages.drawing_route_page import DrawingRoutePage


class TestDrawingRoute:

    @pytest.mark.parametrize('address_from, address_where, expected_result',(
        (data.ADDRESS_FROM, data.ADDRESS_WHERE, (DrawingRoutePageLocators.START_POINT and DrawingRoutePageLocators.END_POINT)),
        (data.ADDRESS_WHERE, data.ADDRESS_FROM, (DrawingRoutePageLocators.START_POINT and DrawingRoutePageLocators.END_POINT))
    ))
    def test_drawing_route(self, driver, address_from, address_where, expected_result):
        drawing_route = DrawingRoutePage(driver)
        assert drawing_route.building_route(address_from, address_where, expected_result) == True

    @pytest.mark.parametrize('address_from, address_where, expected_result', (
            (data.ADDRESS_FROM, data.ADDRESS_FROM, DrawingRoutePageLocators.TEXT_RESULT_ROUTE_SELECTION_BLOCK),
            (data.ADDRESS_WHERE, data.ADDRESS_WHERE, DrawingRoutePageLocators.TEXT_RESULT_ROUTE_SELECTION_BLOCK)
    ))
    def test_drawing_route_selection_block_with_identical_address(self, driver, address_from, address_where, expected_result):
        drawing_route = DrawingRoutePage(driver)
        assert drawing_route.building_route(address_from, address_where, expected_result) == True


    @pytest.mark.parametrize('address_from, address_where, expected_result', (
            (data.ADDRESS_FROM, data.ADDRESS_WHERE, DrawingRoutePageLocators.ROUTE_SELECTION_BLOCK),
            (data.ADDRESS_WHERE, data.ADDRESS_FROM, DrawingRoutePageLocators.ROUTE_SELECTION_BLOCK)
    ))
    def test_drawing_route_selection_block_with_not_identical_address(self, driver, address_from, address_where, expected_result):
        drawing_route = DrawingRoutePage(driver)
        assert drawing_route.building_route(address_from, address_where, expected_result) == True


