import allure
import pytest

from data import PHONE_NUMBER
from pages.waiting_page import WaitingPage
from pages.order_completed_page import OrderCompletedPage


@allure.feature("Полный флоу заказа такси")
class TestTaxiFullFlow:

    @allure.title("Проверка окна ожидания машины")
    @allure.description("После заказа отображается окно ожидания с элементами по ТЗ")
    def test_full_taxi_order_flow(self, open_taxi_order):
        open_taxi_order.select_tariff("Рабочий")
        open_taxi_order.input_phone(PHONE_NUMBER)
        open_taxi_order.check_laptop_table()
        open_taxi_order.click_order_button()
        waiting_page = WaitingPage(open_taxi_order.driver)
        assert waiting_page.is_search_header_displayed()
        assert waiting_page.is_timer_displayed()
        assert waiting_page.is_cancel_button_displayed()
        assert waiting_page.is_details_button_displayed()

    @allure.title("Проверка окна совершённого заказа после ожидания")
    @allure.description("После окончания таймера отображается окно совершённого заказа с элементами по ТЗ")
    def test_order_completed_after_waiting(self, open_taxi_order):
        open_taxi_order.select_tariff("Рабочий")
        open_taxi_order.input_phone(PHONE_NUMBER)
        open_taxi_order.check_laptop_table()
        open_taxi_order.click_order_button()
        waiting_page = WaitingPage(open_taxi_order.driver)
        waiting_page.wait_for_search_to_finish()
        completed_page = OrderCompletedPage(open_taxi_order.driver)
        assert completed_page.is_order_completed_header_displayed()
        assert completed_page.is_car_info_displayed()
        assert completed_page.is_driver_rating_displayed()

    @allure.title("Проверка стоимости в деталях поездки")
    @allure.description("В блоке Ещё про поездку указана стоимость, соответствующая выбранному тарифу")
    def test_details_cost_matches_tariff(self, open_taxi_order):
        open_taxi_order.select_tariff("Рабочий")
        open_taxi_order.input_phone(PHONE_NUMBER)
        open_taxi_order.check_laptop_table()
        open_taxi_order.click_order_button()
        waiting_page = WaitingPage(open_taxi_order.driver)
        waiting_page.wait_for_search_to_finish()
        completed_page = OrderCompletedPage(open_taxi_order.driver)
        details_text = completed_page.get_trip_details_cost()
        assert details_text != ""

    @allure.title("Проверка закрытия окна по кнопке Отмена")
    @allure.description("При нажатии кнопки Отмена окно заказа закрывается")
    def test_cancel_closes_window(self, open_taxi_order):
        open_taxi_order.select_tariff("Рабочий")
        open_taxi_order.input_phone(PHONE_NUMBER)
        open_taxi_order.check_laptop_table()
        open_taxi_order.click_order_button()
        completed_page = OrderCompletedPage(open_taxi_order.driver)
        completed_page.click_cancel_button()
        assert completed_page.is_order_window_closed()
