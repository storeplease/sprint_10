import allure

from data import TRANSPORT_TYPES


@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:

    @allure.title("Проверка переключения между Оптимальный и Быстрый")
    @allure.description("При переключении вида маршрута меняется активный таб и пересчитываются время/стоимость")
    def test_switch_optimal_to_fast(self, enter_addresses):
        assert enter_addresses.is_fast_tab_active()
        time_fast = enter_addresses.get_route_time()
        cost_fast = enter_addresses.get_route_cost()
        enter_addresses.switch_to_optimal()
        assert enter_addresses.is_optimal_tab_active()
        time_optimal = enter_addresses.get_route_time()
        cost_optimal = enter_addresses.get_route_cost()
        assert cost_optimal != cost_fast

    @allure.title("Проверка активации типов транспорта в режиме Свой")
    @allure.description("При выборе Своего маршрута активны все 6 типов передвижения")
    def test_switch_to_custom_activates_types(self, enter_addresses):
        enter_addresses.switch_to_custom()
        assert enter_addresses.is_custom_tab_active()
        assert enter_addresses.get_transport_type_count() == 6

    @allure.title("Проверка кнопки Вызвать такси в режиме Быстрый")
    @allure.description("При выборе Быстрого маршрута активна кнопка Вызвать такси")
    def test_fast_mode_call_taxi_button_active(self, enter_addresses):
        enter_addresses.switch_to_fast()
        assert enter_addresses.is_call_taxi_button_displayed()

    @allure.title("Проверка кнопки Забронировать в режиме Свой+Драйв")
    @allure.description("При выборе Своего маршрута и типа Драйв активна кнопка Забронировать")
    def test_custom_drive_book_button_active(self, enter_addresses):
        enter_addresses.switch_to_custom()
        enter_addresses.click_transport_drive()
        assert enter_addresses.is_book_button_displayed()
