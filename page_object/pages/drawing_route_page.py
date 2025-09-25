import allure

import data
from page_object.locators.drawing_route_page_locators import DrawingRoutePageLocators
from page_object.pages.base_page import BasePage


class DrawingRoutePage(BasePage):

    @allure.step("Построение маршрута")
    def building_route(self, address_from=data.ADDRESS_FROM, address_where=data.ADDRESS_WHERE, expected_result=DrawingRoutePageLocators.ROUTE_SELECTION_BLOCK):
        self.go_to_url(data.BASE_URL)
        self.find_element_with_wait(DrawingRoutePageLocators.INPUT_ADDRESS_FROM)
        self.add_text_to_element(DrawingRoutePageLocators.INPUT_ADDRESS_FROM, address_from)
        self.add_text_to_element(DrawingRoutePageLocators.INPUT_ADDRESS_WHERE, address_where)

        if self.find_element_with_wait(expected_result):
            return True
        return False
