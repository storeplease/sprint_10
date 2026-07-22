import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.waiting_locators import WaitingLocators
from pages.base_page import BasePage


class WaitingPage(BasePage):

    @allure.step("Проверить, что заголовок Поиск машины отображается")
    def is_search_header_displayed(self):
        return self.is_element_present(WaitingLocators.ORDER_HEADER_TITLE)

    @allure.step("Проверить, что таймер отображается")
    def is_timer_displayed(self):
        return self.is_element_present(WaitingLocators.ORDER_HEADER_TIME)

    @allure.step("Проверить, что кнопка Отменить отображается")
    def is_cancel_button_displayed(self):
        return self.is_element_present(WaitingLocators.CANCEL_BUTTON)

    @allure.step("Проверить, что кнопка Детали отображается")
    def is_details_button_displayed(self):
        return self.is_element_present(WaitingLocators.DETAILS_BUTTON)

    @allure.step("Дождаться окончания таймера поиска машины")
    def wait_for_search_to_finish(self):
        WebDriverWait(self.driver, 60).until(
            EC.invisibility_of_element_located(WaitingLocators.ORDER_HEADER_TIME)
        )
