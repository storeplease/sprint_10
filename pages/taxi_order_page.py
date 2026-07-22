import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.taxi_order_locators import TaxiOrderLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):

    @allure.step("Проверить, что все 6 тарифов отображаются")
    def is_all_tariffs_displayed(self):
        self.wait.until(lambda d: len(d.find_elements(*TaxiOrderLocators.TARIFF_CARD)) >= 6)
        cards = self.driver.find_elements(*TaxiOrderLocators.TARIFF_CARD)
        return len(cards) == 6

    @allure.step("Получить название активного тарифа")
    def get_active_tariff_name(self):
        active_tcard = self.driver.find_element(*TaxiOrderLocators.TCARD_ACTIVE)
        return active_tcard.find_element(*TaxiOrderLocators.TCARD_TITLE).text

    @allure.step("Выбрать тариф '{tariff_name}'")
    def select_tariff(self, tariff_name):
        locator = TaxiOrderLocators.tariff_card_locator(tariff_name)
        self.scroll_to_element(locator)
        self.click_to_element(locator)

    @allure.step("Навести на иконку i тарифа '{tariff_name}'")
    def hover_tariff_info_icon(self, tariff_name):
        self.select_tariff(tariff_name)
        card_locator = TaxiOrderLocators.tariff_card_locator(tariff_name)
        self.scroll_to_element(card_locator)
        card = self.driver.find_element(*card_locator)
        icon = card.find_element(By.CSS_SELECTOR, '.i-button')
        try:
            ActionChains(self.driver).move_to_element(icon).perform()
        except Exception:
            pass
        WebDriverWait(self.driver, 5, poll_frequency=0.2).until(lambda d: any(
            "show" in t.get_attribute("class")
            for t in d.find_elements(*TaxiOrderLocators.I_FLOATING_TOOLTIP)
        ))

    @allure.step("Проверить, что тултип тарифа отображается")
    def is_tariff_tooltip_displayed(self):
        return any(
            "show" in t.get_attribute("class")
            for t in self.driver.find_elements(*TaxiOrderLocators.I_FLOATING_TOOLTIP)
        )

    @allure.step("Получить текст описания тарифа")
    def get_tariff_tooltip_text(self):
        for t in self.driver.find_elements(*TaxiOrderLocators.I_FLOATING_TOOLTIP):
            if "show" in t.get_attribute("class"):
                return t.find_element(*TaxiOrderLocators.I_DPREFIX).text
        return ""

    @allure.step("Проверить, что поле Телефон отображается")
    def is_phone_field_displayed(self):
        return self.is_element_present(TaxiOrderLocators.PHONE_INPUT)

    @allure.step("Проверить, что поле Способ оплаты отображается")
    def is_payment_method_displayed(self):
        return self.is_element_present(TaxiOrderLocators.PP_SELECTOR)

    @allure.step("Проверить, что поле Комментарий водителю отображается")
    def is_driver_comment_displayed(self):
        return self.is_element_present(TaxiOrderLocators.COMMENT_INPUT)

    @allure.step("Проверить, что блок Требования к заказу отображается")
    def is_order_requirements_displayed(self):
        return self.is_element_displayed(TaxiOrderLocators.REQS_SECTION)

    @allure.step("Ввести телефон '{phone}'")
    def input_phone(self, phone):
        self.scroll_and_input(TaxiOrderLocators.PHONE_INPUT, phone)

    @allure.step("Включить чекбокс Столик для ноутбука")
    def check_laptop_table(self):
        self.js_click(TaxiOrderLocators.REQS_HEAD)
        self.js_click(TaxiOrderLocators.LAPTOP_SWITCH)

    @allure.step("Нажать кнопку Ввести номер и заказать")
    def click_order_button(self):
        self.click_to_element(TaxiOrderLocators.SMART_BUTTON_MAIN)

    @allure.step("Получить стоимость активного тарифа")
    def get_active_tariff_price(self):
        return self.get_element_text(TaxiOrderLocators.TCARD_PRICE)
