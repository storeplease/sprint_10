from selenium.webdriver.common.by import By


class WaitingLocators:
    ORDER_MODAL = By.XPATH, '//div[contains(@class,"order")]'
    OVERLAY = By.CSS_SELECTOR, '.overlay'
    ORDER_HEADER_TITLE = By.CSS_SELECTOR, '.order-header-title'
    ORDER_HEADER_TIME = By.CSS_SELECTOR, '.order-header-time'
    ORDER_BODY = By.CSS_SELECTOR, '.order-body'
    ORDER_SUBBODY = By.CSS_SELECTOR, '.order-subbody'
    ORDER_BTN_GROUP = By.CSS_SELECTOR, '.order-btn-group'
    CANCEL_BUTTON = By.XPATH, '//div[contains(@class,"order-btn-group")][.//div[text()="Отменить"]]//button[contains(@class,"order-button")]'
    DETAILS_BUTTON = By.XPATH, '//div[text()="Детали"]'
    CLOSE_BUTTON = By.CSS_SELECTOR, '.close-button'
