from page_object.locators.order_taxi_page_locators import OrderTaxiPageLocators
from page_object.pages.base_page import BasePage


class OrderTaxiPage(BasePage):
    def switch_to_tab_optimal(self):
        price_of_trip = self.get_text_to_element(OrderTaxiPageLocators.TEXT_PRICE_OF_TRIP)
        duration_of_trip = self.get_text_to_element(OrderTaxiPageLocators.TEXT_DURATION_OF_TRIP)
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

    def open_order_taxi_form(self):
        self.find_element_with_wait(OrderTaxiPageLocators.BUTTON_ORDER_TAXI)
        self.click_to_element(OrderTaxiPageLocators.BUTTON_ORDER_TAXI)
        if (self.find_element_with_wait(OrderTaxiPageLocators.SET_TARIFF_CARDS)
                and self.find_element_with_wait(OrderTaxiPageLocators.TAB_TARIFF_CARD_ACTIVE)):
            return True
        return False

    def open_description_of_rate(self, card, pop_up_card):
        self.open_order_taxi_form()
        self.click_to_element(card)
        self.find_element_with_wait(OrderTaxiPageLocators.ICON_INFO_ACTIVE_TARIFF)
        self.click_to_element(OrderTaxiPageLocators.ICON_INFO_ACTIVE_TARIFF)
        if self.find_element_with_wait(pop_up_card):
            return True
        return False

    def visible_block_with_fields(self):
        self.open_order_taxi_form()
        if self.find_element_with_wait(OrderTaxiPageLocators.FIELD_PHONE)\
                and self.find_element_with_wait(OrderTaxiPageLocators.FIELD_COMMENT)\
                and self.find_element_with_wait(OrderTaxiPageLocators.FIELD_PAYMENT_METHOD)\
                and self.find_element_with_wait(OrderTaxiPageLocators.FIELD_REQUIREMENTS_FOR_ORDER):
            return True
        return False