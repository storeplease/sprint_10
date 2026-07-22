import allure
import pytest

from pages.main_page import MainPage


@allure.feature("Отрисовка маршрута")
class TestRouteRendering:

    @allure.title("Проверка отрисовки двух точек на карте")
    @allure.description("При вводе двух разных адресов на карте отображаются две точки начала и конца маршрута")
    def test_two_points_on_map(self, driver):
        main_page = MainPage(driver)
        main_page.enter_address_from("Хамовнический вал, 34")
        main_page.enter_address_to("Зубовский бульвар, 37")
        assert main_page.is_route_selection_visible()
