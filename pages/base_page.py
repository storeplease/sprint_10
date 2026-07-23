import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    @allure.step("Открыть страницу {url}")
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step("Найти элемент {locator}")
    def find_element_with_wait(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step("Найти элементы {locator}")
    def find_elements_with_wait(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    @allure.step("Найти элемент {locator} (presence)")
    def find_element_present(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step("Кликнуть по элементу {locator}")
    def click_to_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    @allure.step("JS-клик по элементу {locator}")
    def js_click(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст '{text}' в элемент {locator}")
    def input_text(self, locator, text):
        element = self.find_element_with_wait(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Ввести текст '{text}' в элемент {locator} (через JS)")
    def scroll_and_input(self, locator, text):
        self.wait.until(EC.presence_of_element_located(locator))
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.driver.execute_script("arguments[0].value = arguments[1];", element, text)

    @allure.step("Получить текст элемента {locator}")
    def get_element_text(self, locator):
        return self.find_element_with_wait(locator).text

    @allure.step("Проверить видимость элемента {locator}")
    def is_element_displayed(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    @allure.step("Проверить наличие элемента в DOM {locator}")
    def is_element_present(self, locator):
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except Exception:
            return False

    @allure.step("Навести курсор на элемент {locator}")
    def hover_element(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        ActionChains(self.driver).move_to_element(element).perform()

    @allure.step("Проскроллить к элементу {locator}")
    def scroll_to_element(self, locator):
        self.wait.until(EC.presence_of_element_located(locator))
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Дождаться исчезновения элемента {locator}")
    def wait_for_element_disappear(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Получить количество элементов {locator}")
    def get_element_count(self, locator):
        return len(self.driver.find_elements(*locator))

    @allure.step("Дождаться выполнения условия")
    def wait_for_condition(self, condition, timeout=5):
        WebDriverWait(self.driver, timeout).until(condition)