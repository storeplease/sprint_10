import pytest
from selenium import webdriver

from data import ADR_FROM, ADR_TO
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage
from urls import APP_URL


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.get(APP_URL)
    yield driver
    driver.quit()


@pytest.fixture
def enter_addresses(driver):
    main_page = MainPage(driver)
    main_page.enter_address_from(ADR_FROM)
    main_page.enter_address_to(ADR_TO)
    return main_page


@pytest.fixture
def open_taxi_order(driver):
    main_page = MainPage(driver)
    main_page.enter_address_from(ADR_FROM)
    main_page.enter_address_to(ADR_TO)
    main_page.switch_to_fast()
    main_page.click_call_taxi_button()
    return TaxiOrderPage(driver)
