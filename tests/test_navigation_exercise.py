import re
from playwright.sync_api import expect
from data.file_data import CONTACT_US_DATA, SUBSCRIPTION_DATA
from pages.cart_pages import CartPage
from pages.contact_us_pages import ContactUsPage


def test_case_06_contact_us_form(home_page):
    home_page.click_contact_us()
    contact_page = ContactUsPage(home_page.page)

    expect(contact_page.get_in_touch_heading()).to_have_text("Get In Touch")
    contact_page.fill_contact_form(
        name=CONTACT_US_DATA["name"],
        email=CONTACT_US_DATA["email"],
        subject=CONTACT_US_DATA["subject"],
        message=CONTACT_US_DATA["message"],
        file_path=CONTACT_US_DATA["upload_file"],
    )
    contact_page.click_submit_and_accept_dialog()

    expect(contact_page.success_alert()).to_have_text(CONTACT_US_DATA["success_message"])
    contact_page.click_home_button()
    expect(home_page.home_slider()).to_be_visible()


def test_case_07_verify_test_cases_page(home_page):
    home_page.click_test_cases()

    expect(home_page.page).to_have_url(re.compile(r".*/test_cases"))
    expect(home_page.test_cases_heading()).to_have_text("Test Cases")


def test_case_10_verify_subscription_in_home_page(home_page):
    home_page.scroll_to_bottom()
    expect(home_page.subscription_heading()).to_have_text("Subscription")

    home_page.subscribe(SUBSCRIPTION_DATA["email"])
    expect(home_page.subscription_success_alert()).to_have_text(
        SUBSCRIPTION_DATA["success_message"]
    )


def test_case_11_verify_subscription_in_cart_page(home_page):
    home_page.click_cart()
    cart_page = CartPage(home_page.page)

    cart_page.scroll_to_bottom()
    expect(cart_page.subscription_heading()).to_have_text("Subscription")

    cart_page.subscribe(SUBSCRIPTION_DATA["email"])
    expect(cart_page.subscription_success_alert()).to_have_text(
        SUBSCRIPTION_DATA["success_message"]
    )


def test_case_25_verify_scroll_up_using_arrow_button_and_scroll_down(home_page):
    home_page.scroll_to_bottom()
    expect(home_page.subscription_heading()).to_have_text("Subscription")

    home_page.click_scroll_up_arrow()
    expect(home_page.hero_text()).to_be_visible()


def test_case_26_verify_scroll_up_without_arrow_button_and_scroll_down(home_page):
    home_page.scroll_to_bottom()
    expect(home_page.subscription_heading()).to_have_text("Subscription")

    home_page.scroll_to_top()
    expect(home_page.hero_text()).to_be_visible()
