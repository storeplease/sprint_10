import allure
import pytest

from data import SAME_ADDRESS_EXPECTED_TEXT
from pages.main_page import MainPage


@allure.feature("Отрисовка блока с выбором маршрута")
class TestRouteSelection:

    @allure.title("Проверка отображения блока выбора маршрута")
    @allure.description("При вводе двух разных адресов отображается блок с выбором маршрута")
    def test_route_selection_block_displayed(self, enter_addresses):
        assert enter_addresses.is_route_selection_visible()

    @allure.title("Проверка текста при одинаковых адресах")
    @allure.description("При вводе одинакового адреса отображается блок 'Авто Бесплатно В пути 0 мин.'")
    def test_same_address_shows_zero_time(self, driver):
        main_page = MainPage(driver)
        main_page.enter_address_from("Хамовнический вал, 34")
        main_page.enter_address_to("Хамовнический вал, 34")
        assert main_page.is_route_selection_visible()
        actual_text = main_page.get_route_selection_text().replace("\n", " ")
        assert SAME_ADDRESS_EXPECTED_TEXT in actual_text
