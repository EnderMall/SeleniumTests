import math

from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import BasePageLocators


class BasePage:
    def __init__(self, browser, url, timeout=10):
        self.browser = browser
        self.url = url
        self.timeout = timeout

    def open(self):
        self.browser.get(self.url)

    def is_element_present(self, how, what):
        try:
            self.browser.find_element(how, what)
        except NoSuchElementException:
            return False
        return True

    def is_not_element_present(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.presence_of_element_located((how, what))
            )
        except TimeoutException:
            return True
        return False

    def is_disappeared(self, how, what, timeout=4):
        try:
            WebDriverWait(
                self.browser,
                timeout,
                poll_frequency=1,
                ignored_exceptions=[StaleElementReferenceException],
            ).until_not(EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return False
        return True

    def go_to_login_page(self):
        self.browser.find_element(*BasePageLocators.LOGIN_LINK).click()

    def go_to_basket_page(self):
        self.browser.find_element(*BasePageLocators.BASKET_LINK).click()

    def should_be_authorized_user(self):
        try:
            WebDriverWait(self.browser, self.timeout).until(
                EC.presence_of_element_located(BasePageLocators.USER_ICON)
            )
        except TimeoutException:
            assert False, (
                "User icon is not presented, probably unauthorised user"
            )

    def solve_quiz_and_get_code(self):
        alert = WebDriverWait(self.browser, self.timeout).until(
            EC.alert_is_present()
        )
        x = alert.text.split(" ")[2]
        answer = str(math.log(abs((12 * math.sin(float(x))))))
        alert.send_keys(answer)
        alert.accept()

        try:
            alert = WebDriverWait(self.browser, 2).until(EC.alert_is_present())
            print(f"Your code: {alert.text}")
            alert.accept()
        except TimeoutException:
            print("No second alert presented")
