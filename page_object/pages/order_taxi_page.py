from page_object.locators.order_taxi_page_locators import OrderTaxiPageLocators
from page_object.pages.base_page import BasePage


class OrderTaxiPage(BasePage):
    def switch_to_tab_optimal(self):
        price_of_trip = self.get_text_to_element(OrderTaxiPageLocators.TEXT_PRICE_OF_TRIP)
        duration_of_trip = self.get_text_to_element(OrderTaxiPageLocators.TEXT_DURATION_OF_TRIP)
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_ORDER_TAXI)
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_NO_ACTIVE_OPTIMAL)
        self.click_to_element(OrderTaxiPageLocators.TAB_NO_ACTIVE_OPTIMAL)
        if (price_of_trip != self.get_text_to_element(OrderTaxiPageLocators.TEXT_PRICE_OF_TRIP)
                and duration_of_trip != self.get_text_to_element(OrderTaxiPageLocators.TEXT_DURATION_OF_TRIP)
                and self.get_text_to_element(OrderTaxiPageLocators.TAB_ACTIVE) == 'Оптимальный'):
            return True
        return False

    def switch_to_tab_mine(self):
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        self.click_to_element(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        if self.get_text_to_element(OrderTaxiPageLocators.TAB_ACTIVE) == 'Свой':
            return True
        return False

    def switch_movement_type_to_drive(self):
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        self.click_to_element(OrderTaxiPageLocators.TAB_NO_ACTIVE_MINE)
        self.find_element_with_wait(OrderTaxiPageLocators.TAB_MOVEMENT_TYPE_DRIVE)
        self.click_to_element(OrderTaxiPageLocators.TAB_MOVEMENT_TYPE_DRIVE)
        if self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_ORDER_DRIVE):
            return True
        return False