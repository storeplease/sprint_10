import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators.order_completed_locators import OrderCompletedLocators
from pages.base_page import BasePage


class OrderCompletedPage(BasePage):

    @allure.step("Проверить, что заголовок окна заказа отображается")
    def is_order_completed_header_displayed(self):
        return self.is_element_present(OrderCompletedLocators.ORDER_HEADER_TITLE)

    @allure.step("Получить заголовок окна заказа")
    def get_order_completed_header_text(self):
        return self.get_element_text(OrderCompletedLocators.ORDER_HEADER_TITLE)

    @allure.step("Проверить, что номер автомобиля отображается")
    def is_car_info_displayed(self):
        return self.is_element_present(OrderCompletedLocators.ORDER_HEADER_CONTENT)

    @allure.step("Проверить, что рейтинг водителя отображается")
    def is_driver_rating_displayed(self):
        return self.is_element_present(OrderCompletedLocators.ORDER_BTN_RATING)

    @allure.step("Нажать кнопку Детали")
    def click_details_button(self):
        self.js_click(OrderCompletedLocators.DETAILS_BUTTON)

    @allure.step("Получить стоимость из секции Ещё про поездку")
    def get_trip_details_cost(self):
        self.wait.until(EC.presence_of_element_located(OrderCompletedLocators.TRIP_COST))
        return self.driver.find_element(*OrderCompletedLocators.TRIP_COST).get_attribute("innerHTML")

    @allure.step("Нажать кнопку Отмена")
    def click_cancel_button(self):
        self.js_click(OrderCompletedLocators.CANCEL_BUTTON)

    @allure.step("Проверить, что окно заказа закрыто")
    def is_order_window_closed(self):
        try:
            self.driver.find_element(By.XPATH, '//div[contains(@class,"order")][contains(@class,"shown")]')
            return False
        except Exception:
            return True
