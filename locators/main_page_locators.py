from selenium.webdriver.common.by import By


class MainPageLocators:
    INPUT_FROM = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " dst-picker-row ")][1]//input'
    INPUT_TO = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " dst-picker-row ")][2]//input'
    INPUT_CLOSE_BUTTON = By.CSS_SELECTOR, '.input-close-button'
    ROUTE_SELECTION_BLOCK = By.CSS_SELECTOR, '.results-container'
    ROUTE_RESULTS_TEXT = By.CSS_SELECTOR, '.results-text'
    ROUTE_RESULTS_IMAGE = By.CSS_SELECTOR, '.results-image'
    MODES_CONTAINER = By.CSS_SELECTOR, '.modes-container'
    TAB_OPTIMAL = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " mode ")][contains(.,"Оптимальный")]'
    TAB_FAST = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " mode ")][contains(.,"Быстрый")]'
    TAB_CUSTOM = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " mode ")][contains(.,"Свой")]'
    TAB_OPTIMAL_ACTIVE = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " mode ")][contains(concat(" ", normalize-space(@class), " "), " active ")][contains(.,"Оптимальный")]'
    TAB_FAST_ACTIVE = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " mode ")][contains(concat(" ", normalize-space(@class), " "), " active ")][contains(.,"Быстрый")]'
    TAB_CUSTOM_ACTIVE = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " mode ")][contains(concat(" ", normalize-space(@class), " "), " active ")][contains(.,"Свой")]'
    TYPE_PICKER = By.CSS_SELECTOR, '.type-picker'
    TYPE_DRIVE = By.CSS_SELECTOR, '.type.drive'
    TYPE_ITEMS = By.XPATH, '//div[contains(concat(" ", normalize-space(@class), " "), " type ")][not(contains(@class,"banned"))][not(contains(@class,"disabled"))]'
    CALL_TAXI_BUTTON = By.XPATH, '//button[contains(text(),"Вызвать такси")]'
    BOOK_BUTTON = By.XPATH, '//button[contains(text(),"Забронировать")]'
    DURATION = By.CSS_SELECTOR, '.duration'
    ROUTE_COST = By.CSS_SELECTOR, '.results-text .text'

    @staticmethod
    def transport_type_locator(type_name):
        return By.XPATH, f'//div[contains(concat(" ", normalize-space(@class), " "), " type ")][contains(.,"{type_name}")]'

    @staticmethod
    def transport_type_active_locator(type_name):
        return By.XPATH, f'//div[contains(concat(" ", normalize-space(@class), " "), " type ")][contains(concat(" ", normalize-space(@class), " "), " active ")][contains(.,"{type_name}")]'
