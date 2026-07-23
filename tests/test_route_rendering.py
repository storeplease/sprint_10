import allure
import pytest
from data import ADR_FROM, ADR_TO

from pages.main_page import MainPage


@allure.feature("Отрисовка маршрута")
class TestRouteRendering:

    @allure.title("Проверка отрисовки двух точек на карте")
    @allure.description("При вводе двух разных адресов на карте отображаются две точки начала и конца маршрута")
    def test_two_points_on_map(self, driver):
        main_page = MainPage(driver)
        main_page.enter_address_from(ADR_FROM)
        main_page.enter_address_to(ADR_TO)
        assert main_page.is_route_selection_visible()
