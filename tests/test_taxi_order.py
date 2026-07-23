import allure
import pytest

from data import TAXI_TARIFFS

@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:

    @allure.title("Проверка отображения всех 6 тарифов")
    @allure.description("В форме заказа такси отображаются все 6 тарифов, один из них активный")
    def test_all_six_tariffs_displayed(self, open_taxi_order):
        assert open_taxi_order.is_all_tariffs_displayed()
        active_tariff = open_taxi_order.get_active_tariff_name()
        assert active_tariff in TAXI_TARIFFS

    @allure.title("Проверка всплывающих подсказок тарифов")
    @allure.description("При наведении на иконку i отображается описание тарифа, соответствующее ТЗ")
    @pytest.mark.xfail(reason="Баг: описания Сонного и Разговорчивого перепутаны местами")
    @pytest.mark.parametrize("tariff_name, expected_desc", TAXI_TARIFFS.items())
    def test_tariff_info_hover(self, open_taxi_order, tariff_name, expected_desc):
        open_taxi_order.hover_tariff_info_icon(tariff_name)
        assert open_taxi_order.is_tariff_tooltip_displayed()
        tooltip_text = open_taxi_order.get_tariff_tooltip_text()
        assert expected_desc in tooltip_text

    @allure.title("Проверка отображения полей формы заказа")
    @allure.description("Под тарифами отображаются поля: Телефон, Способ оплаты, Комментарий водителю, Требования")
    def test_order_form_fields_displayed(self, open_taxi_order):
        assert open_taxi_order.is_phone_field_displayed()
        assert open_taxi_order.is_payment_method_displayed()
        assert open_taxi_order.is_driver_comment_displayed()
        assert open_taxi_order.is_order_requirements_displayed()
