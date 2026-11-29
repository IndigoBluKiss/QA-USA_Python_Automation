from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


# Defining the page class, locators and method in the class
class UrbanRoutesPage:

    FROM_LOCATOR = (By.ID, 'from')
    TO_LOCATOR = (By.ID, 'to')

    CUSTOM_TAXI_BUTTON = (By.XPATH, '//button[contains(@class, "button round") and contains(text(), "Call a taxi")]')
    SUPPORTIVE_ACTIVE = (By.XPATH, "//div[contains(@class, 'tcard-title') and contains(text(), 'Supportive')]/ancestor::div[contains(@class, 'tcard') and contains(@class, 'active')]")
    SUPPORTIVE_CLICK = (By.XPATH, "//div[contains(@class, 'tcard-title') and contains(text(), 'Supportive')]/ancestor::div[contains(@class, 'tcard')]")
    SUPPORTIVE_ASSERTION = (By.XPATH, "//div[contains(@class, 'tcard') and contains(@class, 'active')]//div[contains(@class, 'tcard-title')]")

    PHONE_NUMBER = (By.ID, 'phone')
    PHONE_NUMBER_BUTTON = (By.XPATH, '//div[text()="Phone number"]')
    PHONE_NUMBER_NEXT_BUTTON = (By.XPATH, "//button[contains(@class, 'button full') and contains(text(), 'Next')]")
    PHONE_NUMBER_CODE_INPUT = (By.ID, 'code')
    PHONE_NUMBER_CONFIRM_BUTTON = (By.XPATH, "//button[contains(@class, 'button') and contains(text(), 'Confirm')]")

    PAYMENT_METHOD_BUTTON = (By.XPATH, "//div[contains(@class, 'pp-button') and contains(@class, 'filled')]")
    PAYMENT_METHOD_ADD_CARD_BUTTON = (By.XPATH, "//div[contains(@class, 'pp-plus-container')]")
    PAYMENT_METHOD_CARD_NUMBER_FIELD = (By.ID, 'number')
    PAYMENT_METHOD_CARD_CODE_FIELD = (By.XPATH, "//div[contains(@class, 'card-code-input')]//input[contains(@id, 'code')]")
    PAYMENT_METHOD_LINK_BUTTON = (By.XPATH, "//button[contains(@class, 'button') and contains(text(), 'Link')]")
    PAYMENT_METHOD_CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'head') and contains(text(), 'Payment method')]/ancestor::div[contains(@class, 'section active')]//button[contains(@class, 'close-button')]")
    PAYMENT_METHOD_ASSERTION_FIELD = (By.XPATH, "//div[contains(@class, 'pp-text') and contains(text(), 'Payment method')]")

    MESSAGE_FOR_DRIVER = (By.ID, 'comment')

    BLANKET_CHECKBOX = (By.CSS_SELECTOR,'input.switch-input')
    BLANKET_SLIDER = (By.CSS_SELECTOR, "span.slider.round")

    ICE_CREAM_PLUS = (By.CSS_SELECTOR, "div.counter-plus")
    ICE_CREAM_VALUE = (By.CSS_SELECTOR, "div.counter-value")

    ORDER_TAXI_BUTTON = (By.CLASS_NAME, 'smart-button-wrapper')
    CAR_SEARCH_TEXT = (By.CSS_SELECTOR, ".order-header-title")

    def __init__(self, driver):
        self.driver = driver

    def enter_from_address(self, from_address):
        self.driver.find_element(*self.FROM_LOCATOR).send_keys(from_address)

    def enter_to_address(self, to_address):
        self.driver.find_element(*self.TO_LOCATOR).send_keys(to_address)

    def get_from_address(self):
        return self.driver.find_element(*self.FROM_LOCATOR).get_attribute('value')

    def get_to_address(self):
        return self.driver.find_element(*self.TO_LOCATOR).get_attribute('value')

    def click_call_taxi(self):
        WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable(self.CUSTOM_TAXI_BUTTON)).click()

    def select_supportive(self):
        if not self.driver.find_elements(*self.SUPPORTIVE_ACTIVE):
            WebDriverWait(self.driver, 3).until(EC.element_to_be_clickable(self.SUPPORTIVE_CLICK)).click()

    def get_supportive_text(self):
        return self.driver.find_element(*self.SUPPORTIVE_ASSERTION).get_attribute('innerHTML')

    def enter_phone_number(self, phone_number):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(self.PHONE_NUMBER_BUTTON))
        element = self.driver.find_element(*self.PHONE_NUMBER_BUTTON)
        element.click()
        wait.until(EC.visibility_of_element_located(self.PHONE_NUMBER))
        element = self.driver.find_element(*self.PHONE_NUMBER)
        element.send_keys(phone_number)
        
    def click_phone_number_next_button(self):
        self.driver.find_element(*self.PHONE_NUMBER_NEXT_BUTTON).click()

    def enter_phone_code(self, phone_code):
        self.driver.find_element(*self.PHONE_NUMBER_CODE_INPUT).send_keys(phone_code)

    def click_confirm_button(self):
        self.driver.find_element(*self.PHONE_NUMBER_CONFIRM_BUTTON).click()

    def get_phone_number(self):
        return self.driver.find_element(*self.PHONE_NUMBER).get_attribute('value')

    def click_payment_method_button(self):
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.PAYMENT_METHOD_BUTTON)).click()
        time.sleep(2)

    def click_payment_method_add_card_button(self):
        WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.PAYMENT_METHOD_ADD_CARD_BUTTON)).click()

    def enter_card_number(self, card_number):
        self.driver.find_element(*self.PAYMENT_METHOD_CARD_NUMBER_FIELD).send_keys(card_number)

    def enter_card_code(self, card_code):
        self.driver.find_element(*self.PAYMENT_METHOD_CARD_CODE_FIELD).send_keys(card_code)

    def click_link_add_card_screen(self):
        self.driver.find_element(*self.PAYMENT_METHOD_LINK_BUTTON).click()

    def close_add_payment_screen(self):
        self.driver.find_element(*self.PAYMENT_METHOD_CLOSE_BUTTON).click()

    def get_payment_method_text(self):
        return self.driver.find_element(*self.PAYMENT_METHOD_ASSERTION_FIELD).get_attribute('innerHTML')

    def enter_message_for_driver(self, message_for_driver):
        self.driver.find_element(*self.MESSAGE_FOR_DRIVER).send_keys(message_for_driver)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.MESSAGE_FOR_DRIVER).get_attribute('value')

    def get_blanket_status(self):
        return self.driver.find_element(*self.BLANKET_CHECKBOX).is_selected()

    def click_blanket_slider(self):
        self.driver.find_element(*self.BLANKET_SLIDER).click()

    def click_counter_plus(self):
        number_of_ice_creams = 2
        for i in range(number_of_ice_creams):
            WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS)).click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ICE_CREAM_VALUE).text

    def click_order_taxi_button(self):
        self.driver.find_element(*self.ORDER_TAXI_BUTTON).click()

    def get_car_search_text(self):
        return self.driver.find_element(*self.CAR_SEARCH_TEXT).text

