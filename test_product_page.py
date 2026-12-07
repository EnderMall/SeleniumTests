import time

import pytest

from pages.basket_page import BasketPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage

PRODUCT_LINK = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
LOGIN_LINK = "http://selenium1py.pythonanywhere.com/accounts/login/"

PROMO_VALUES = [
    "offer0",
    "offer1",
    "offer2",
    "offer3",
    "offer4",
    "offer5",
    "offer6",
    pytest.param(
        "offer7",
        marks=pytest.mark.xfail(
            reason="Known bug: product name in the success message has an extra word"
        ),
    ),
    "offer8",
    "offer9",
]


class TestProductPageFromGuest:
    @pytest.mark.need_review
    def test_guest_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.add_to_basket()
        page.should_be_product_name_in_success_message(page.get_product_name())
        page.should_be_basket_total_equal_to_product_price(page.get_product_price())

    def test_guest_should_see_login_link_on_product_page(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.should_be_login_link()

    @pytest.mark.need_review
    def test_guest_can_go_to_login_page_from_product_page(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.go_to_login_page()
        login_page = LoginPage(browser, browser.current_url)
        login_page.should_be_login_page()

    @pytest.mark.need_review
    def test_guest_cant_see_product_in_basket_opened_from_product_page(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.go_to_basket_page()
        basket_page = BasketPage(browser, browser.current_url)
        basket_page.should_be_empty_basket()

    def test_guest_cant_see_success_message(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.should_not_be_success_message()

    @pytest.mark.xfail(reason="Success message appears right after adding a product")
    def test_guest_cant_see_success_message_after_adding_product_to_basket(
        self, browser
    ):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.add_to_basket()
        page.should_not_be_success_message()

    @pytest.mark.xfail(reason="Success message does not disappear")
    def test_message_disappeared_after_adding_product_to_basket(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.add_to_basket()
        page.should_be_success_message_disappeared()


class TestProductPageWithPromo:
    @pytest.mark.parametrize("promo", PROMO_VALUES)
    def test_guest_can_add_product_to_basket_with_promo(self, browser, promo):
        page = ProductPage(browser, f"{PRODUCT_LINK}?promo={promo}")
        page.open()
        page.add_to_basket()
        page.solve_quiz_and_get_code()
        page.should_be_product_name_in_success_message(page.get_product_name())
        page.should_be_basket_total_equal_to_product_price(page.get_product_price())


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        page = LoginPage(browser, LOGIN_LINK)
        page.open()
        page.register_new_user(
            str(time.time()) + "@fakemail.org", "Testpass123!"
        )
        page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.should_not_be_success_message()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, PRODUCT_LINK)
        page.open()
        page.add_to_basket()
        page.should_be_product_name_in_success_message(page.get_product_name())
        page.should_be_basket_total_equal_to_product_price(page.get_product_price())
