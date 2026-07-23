from selenium.webdriver.common.by import By


class TaxiOrderLocators:
    TARIFF_PICKER = By.CSS_SELECTOR, '.tariff-picker'
    TARIFFS_ARROW_BUTTON = By.CSS_SELECTOR, '.tariffs-arrow-button'
    TARIFF_CARDS = By.CSS_SELECTOR, '.tariff-cards'
    TARIFF_CARD = By.CSS_SELECTOR, '.tcard'
    TCARD_ACTIVE = By.CSS_SELECTOR, '.tcard.active'
    TCARD_TITLE = By.CSS_SELECTOR, '.tcard-title'
    TCARD_PRICE = By.CSS_SELECTOR, '.tcard-price'
    I_BUTTON = By.CSS_SELECTOR, '.i-button'
    I_FLOATING_TOOLTIP = By.CSS_SELECTOR, '.i-floating-tooltip'
    I_DPREFIX = By.CSS_SELECTOR, '.i-dPrefix'
    I_TITLE = By.CSS_SELECTOR, '.i-title'
    PHONE_INPUT = By.XPATH, '//input[contains(@placeholder,"+7")]'
    PP_SELECTOR = By.CSS_SELECTOR, '.pp-selector'
    PP_VALUE_TEXT = By.CSS_SELECTOR, '.pp-value-text'
    COMMENT_INPUT = By.XPATH, '//input[@name="comment"]'
    REQS_SECTION = By.CSS_SELECTOR, '.reqs'
    REQS_HEADER = By.CSS_SELECTOR, '.reqs-header'
    REQS_HEAD = By.CSS_SELECTOR, '.reqs-head'
    REQS_BODY = By.CSS_SELECTOR, '.reqs-body'
    REQS_ARROW = By.CSS_SELECTOR, '.reqs-arrow'
    LAPTOP_SWITCH = By.XPATH, (
        '//div[contains(@class,"r-sw-label")][contains(.,"Столик")]'
        '/following-sibling::div[contains(@class,"r-sw")]'
        '//div[contains(concat(" ", normalize-space(@class), " "), " switch ")]'
    )
    SMART_BUTTON_MAIN = By.CSS_SELECTOR, '.smart-button-main'

    @staticmethod
    def tariff_info_icon_locator(tariff_name):
        return By.XPATH, (
            f'//div[contains(@class,"tcard-title")][contains(.,"{tariff_name}")]'
            f'/ancestor::div[contains(@class,"tcard")]'
            f'//div[contains(@class,"i-button")]'
        )

    @staticmethod
    def tariff_card_locator(tariff_name):
        return By.XPATH, (
            f'//div[contains(@class,"tcard-title")][contains(.,"{tariff_name}")]'
            f'/ancestor::div[contains(@class,"tcard")]'
        )
