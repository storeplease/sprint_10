import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Ввести адрес '{address}' в поле Откуда")
    def enter_address_from(self, address):
        self.input_text(MainPageLocators.INPUT_FROM, address)

    @allure.step("Ввести адрес '{address}' в поле Куда")
    def enter_address_to(self, address):
        self.input_text(MainPageLocators.INPUT_TO, address)

    @allure.step("Проверить видимость блока выбора маршрута")
    def is_route_selection_visible(self):
        return self.is_element_displayed(MainPageLocators.ROUTE_SELECTION_BLOCK)

    @allure.step("Получить текст из блока с маршрутом")
    def get_route_selection_text(self):
        return self.get_element_text(MainPageLocators.ROUTE_RESULTS_TEXT)

    @allure.step("Переключить на вид маршрута Оптимальный")
    def switch_to_optimal(self):
        self.js_click(MainPageLocators.TAB_OPTIMAL)

    @allure.step("Переключить на вид маршрута Быстрый")
    def switch_to_fast(self):
        self.js_click(MainPageLocators.TAB_FAST)

    @allure.step("Переключить на вид маршрута Свой")
    def switch_to_custom(self):
        self.js_click(MainPageLocators.TAB_CUSTOM)

    @allure.step("Проверить, что таб Оптимальный активен")
    def is_optimal_tab_active(self):
        return self.is_element_present(MainPageLocators.TAB_OPTIMAL_ACTIVE)

    @allure.step("Проверить, что таб Быстрый активен")
    def is_fast_tab_active(self):
        return self.is_element_present(MainPageLocators.TAB_FAST_ACTIVE)

    @allure.step("Проверить, что таб Свой активен")
    def is_custom_tab_active(self):
        return self.is_element_present(MainPageLocators.TAB_CUSTOM_ACTIVE)

    @allure.step("Получить время маршрута")
    def get_route_time(self):
        return self.get_element_text(MainPageLocators.DURATION)

    @allure.step("Получить стоимость маршрута")
    def get_route_cost(self):
        return self.get_element_text(MainPageLocators.ROUTE_COST)

    @allure.step("Проверить, что тип передвижения '{type_name}' активен")
    def is_transport_type_active(self, type_name):
        locator = MainPageLocators.transport_type_active_locator(type_name)
        return self.is_element_present(locator)

    @allure.step("Выбрать тип передвижения Драйв")
    def click_transport_drive(self):
        self.js_click(MainPageLocators.TYPE_DRIVE)

    @allure.step("Получить количество видимых типов транспорта")
    def get_transport_type_count(self):
        return len(self.driver.find_elements(*MainPageLocators.TYPE_ITEMS))

    @allure.step("Проверить, что кнопка Вызвать такси активна")
    def is_call_taxi_button_displayed(self):
        return self.is_element_present(MainPageLocators.CALL_TAXI_BUTTON)

    @allure.step("Проверить, что кнопка Забронировать активна")
    def is_book_button_displayed(self):
        return self.is_element_present(MainPageLocators.BOOK_BUTTON)

    @allure.step("Нажать кнопку Вызвать такси")
    def click_call_taxi_button(self):
        self.click_to_element(MainPageLocators.CALL_TAXI_BUTTON)
