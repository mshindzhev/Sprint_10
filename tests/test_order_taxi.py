import allure
import pytest

import data
from page_object.locators.order_taxi_page_locators import OrderTaxiPageLocators
from page_object.pages.order_taxi_page import OrderTaxiPage


class TestOrderTaxi:

    @allure.title('Проверка переключения на таб Оптимальный')
    def test_switch_to_tab_optimal(self, driver, build_route):
        with allure.step('Проверить, что произошло переключение на таб Оптимальный'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_to_tab_optimal() == True

    @allure.title('Проверка переключения на таб Свой')
    def test_switch_to_tab_mine(self, driver, build_route):
        with allure.step('Проверить, что произошло переключение на таб Свой'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_to_tab_mine() == True

    @allure.title('Проверка открытия раздела Драйв')
    def test_switch_movement_type_to_drive(self, driver, build_route):
        with allure.step('Проверить, что произошло открытие раздела Драйв'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_movement_type_to_drive() == True

    @allure.title('Проверка открытия формы заказа Такси')
    def test_open_order_taxi_form(self, driver, build_route):
        with allure.step('Проверить отображение формы заказа Такси'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.open_order_taxi_form() == True

    @allure.title('Проверка отображения деталей тарифа')
    @pytest.mark.xfail
    @pytest.mark.parametrize('card, subtitle_card, pop_up_card, expect_subtitle', (
            (OrderTaxiPageLocators.CARD_OF_FARE_WORKER, OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_WORKER, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_WORKER, data.EXCEPT_SUBTITLE_POP_UP_WORKER),
            (OrderTaxiPageLocators.CARD_OF_FARE_SLEEPY, OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_SLEEPY, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_SLEEPY, data.EXCEPT_SUBTITLE_POP_UP_SLEEPY),
            (OrderTaxiPageLocators.CARD_OF_FARE_VACATION, OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_VACATION, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_VACATION, data.EXCEPT_SUBTITLE_POP_UP_VACATION),
            (OrderTaxiPageLocators.CARD_OF_FARE_TALKATIVE, OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_TALKATIVE, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_TALKATIVE, data.EXCEPT_SUBTITLE_POP_UP_TALKATIVE),
            (OrderTaxiPageLocators.CARD_OF_FARE_COMFORT, OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_COMFORT, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_COMFORT, data.EXCEPT_SUBTITLE_POP_UP_COMFORT),
            (OrderTaxiPageLocators.CARD_OF_FARE_GLOSSY, OrderTaxiPageLocators.SUBTITLE_POP_UP_DESCRIPTION_OF_FARE_GLOSSY, OrderTaxiPageLocators.POP_UP_DESCRIPTION_OF_FARE_GLOSSY, data.EXCEPT_SUBTITLE_POP_UP_GLOSSY)
    ))
    def test_open_description_of_rate(self, driver, build_route, card, subtitle_card, pop_up_card, expect_subtitle):
        with allure.step('Проверить, что отображается описание тарифа'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.open_description_of_rate(card, subtitle_card, pop_up_card, expect_subtitle) == True

    @allure.title('Проверка отображения полей для заказа Такси')
    def test_visible_block_with_fields(self, driver, build_route):
        with allure.step('Проверить, что отображаются поля для заказа Такси'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.visible_block_with_fields() == True

    @allure.title('Проверка перехода на поиск Такси')
    def test_switch_to_car_search(self, driver, build_route):
        with allure.step('Проверить, что произошел переход на поиск Такси'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.switch_to_car_search() == True

    @allure.title('Проверка создания заказа Такси')
    def test_create_order_taxi(self, driver, build_route):
        with allure.step('Проверить, что заказ Такси успешно создан'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.create_order_taxi() == True

    @allure.title('Проверка закрытия заказа Такси')
    @pytest.mark.xfail
    def test_close_order_taxi_page(self, driver, build_route):
        with allure.step('Проверить, что заказ Такси закрыт'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.close_order_taxi_page() == True

    @allure.title('Проверка открытие деталей заказа Такси')
    def test_open_details_order_taxi_page(self, driver, build_route):
        with allure.step('Проверить, что отображаются детали заказа Такси'):
            order_taxi = OrderTaxiPage(driver)
            assert order_taxi.open_details_order_taxi_page() == True


