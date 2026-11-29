import data
import helpers
import data
from pages import UrbanRoutesPage
import time
from selenium import webdriver

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        # do not modify - we need additional logging enabled in order to retrieve phone confirmation code
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Connected to the Urban Routes server")
        else:
            print("Cannot connect to Urban Routes. Check the server is on and still running")


    def test_set_route(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        from_value = page.get_from_address()
        to_value = page.get_to_address()
        assert from_value == data.ADDRESS_FROM
        assert to_value == data.ADDRESS_TO

    def test_select_plan(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        assert page.get_supportive_text() == 'Supportive'

    def test_fill_phone_number(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        page.enter_phone_number(data.PHONE_NUMBER)
        page.click_phone_number_next_button()
        phone_code = helpers.retrieve_phone_code(self.driver)
        page.enter_phone_code(phone_code)
        page.click_confirm_button()
        value = page.get_phone_number()
        assert value == data.PHONE_NUMBER

    def test_fill_card(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        page.click_payment_method_button()
        page.click_payment_method_add_card_button()
        page.enter_card_number(data.CARD_NUMBER)
        page.enter_card_code(data.CARD_CODE)
        page.click_link_add_card_screen()
        page.close_add_payment_screen()
        assert page.get_payment_method_text() == 'Payment method'

    def test_message_for_driver(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        page.enter_message_for_driver(data.MESSAGE_FOR_DRIVER)
        value = page.get_message_for_driver()
        assert value == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        blanket_before = page.get_blanket_status()
        page.click_blanket_slider()
        blanket_after = page.get_blanket_status()
        assert blanket_before != blanket_after

    def test_order_2_ice_creams(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        page.click_counter_plus()
        assert page.get_ice_cream_count() == '2'

    def test_car_search_model_appears(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_address(data.ADDRESS_FROM)
        page.enter_to_address(data.ADDRESS_TO)
        page.click_call_taxi()
        page.select_supportive()
        page.enter_phone_number(data.PHONE_NUMBER)
        page.click_phone_number_next_button()
        phone_code = helpers.retrieve_phone_code(self.driver)
        page.enter_phone_code(phone_code)
        page.click_confirm_button()
        page.enter_message_for_driver(data.MESSAGE_FOR_DRIVER)
        page.click_order_taxi_button()
        assert page.get_car_search_text() == 'Car search'

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

