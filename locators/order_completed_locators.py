from selenium.webdriver.common.by import By


class OrderCompletedLocators:
    ORDER_MODAL = By.XPATH, '//div[contains(@class,"order")]'
    OVERLAY = By.CSS_SELECTOR, '.overlay'
    ORDER_HEADER_TITLE = By.CSS_SELECTOR, '.order-header-title'
    ORDER_HEADER_TIME = By.CSS_SELECTOR, '.order-header-time'
    ORDER_HEADER_CONTENT = By.CSS_SELECTOR, '.order-header-content'
    ORDER_BODY = By.CSS_SELECTOR, '.order-body'
    ORDER_SUBBODY = By.CSS_SELECTOR, '.order-subbody'
    ORDER_BTN_GROUP = By.CSS_SELECTOR, '.order-btn-group'
    ORDER_BTN_RATING = By.CSS_SELECTOR, '.order-btn-rating'
    CANCEL_BUTTON = By.XPATH, '//div[contains(@class,"order-btn-group")][.//div[text()="Отменить"]]//button[contains(@class,"order-button")]'
    DETAILS_BUTTON = By.XPATH, '//div[text()="Детали"]'
    ORDER_DETAILS = By.CSS_SELECTOR, '.order-details'
    ORDER_DETAILS_ROW = By.CSS_SELECTOR, '.order-details-row'
    ORDER_DETAILS_ICON = By.CSS_SELECTOR, '.order-details-icon'
    ORDER_DETAILS_CONTENT = By.CSS_SELECTOR, '.order-details-content'
    TRIP_COST = By.CSS_SELECTOR, '.order-details-row:last-child .o-d-sh'
    CLOSE_BUTTON = By.CSS_SELECTOR, '.close-button'
    ORDER_SHOWN = By.XPATH, '//div[contains(@class,"order")][contains(@class,"shown")]'
