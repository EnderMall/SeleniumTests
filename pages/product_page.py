from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage
from .locators import BasePageLocators, ProductPageLocators


class ProductPage(BasePage):
    def add_to_basket(self):
        self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON).click()

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def should_be_login_link(self):
        assert self.is_element_present(
            *BasePageLocators.LOGIN_LINK
        ), "Login link is not presented"

    def should_be_product_name_in_success_message(self, product_name):
        message_name = WebDriverWait(self.browser, self.timeout).until(
            EC.visibility_of_element_located(
                ProductPageLocators.SUCCESS_MESSAGE_NAME
            )
        ).text
        assert message_name == product_name, (
            f"Product name in message '{message_name}' "
            f"does not match product name '{product_name}'"
        )

    def should_be_basket_total_equal_to_product_price(self, product_price):
        message = WebDriverWait(self.browser, self.timeout).until(
            EC.visibility_of_element_located(
                ProductPageLocators.BASKET_TOTAL_MESSAGE
            )
        ).text
        assert product_price in message, (
            f"Product price '{product_price}' is not in basket message '{message}'"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message is presented, but should not be"

    def should_be_success_message_disappeared(self):
        assert self.is_disappeared(
            *ProductPageLocators.SUCCESS_MESSAGE
        ), "Success message is not disappeared"
