import os
import re
from playwright.sync_api import expect
from data.file_data import LOGIN_DATA, PAYMENT_DATA, REGISTER_USER, generate_unique_email
from pages.cart_pages import CartPage
from pages.checkout_pages import CheckoutPage
from pages.login_pages import LoginPage


def _assert_address_box_matches_user(address_box, user):
    expect(address_box).to_contain_text(f"{user['title']}. {user['first_name']} {user['last_name']}")
    expect(address_box).to_contain_text(user["company"])
    expect(address_box).to_contain_text(user["address1"])
    expect(address_box).to_contain_text(user["address2"])
    expect(address_box).to_contain_text(f"{user['city']} {user['state']} {user['zipcode']}")
    expect(address_box).to_contain_text(user["country"])
    expect(address_box).to_contain_text(user["mobile_number"])


def test_case_14_place_order_register_while_checkout(home_page):
    user = {**REGISTER_USER, "email": generate_unique_email()}

    home_page.add_product_from_home(0)
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    expect(cart_page.page).to_have_url(re.compile(r".*/view_cart"))
    cart_page.click_proceed_to_checkout()
    cart_page.click_register_login_in_modal()

    login_page = LoginPage(home_page.page)
    login_page.register_new_account(user)
    expect(login_page.account_created_heading()).to_have_text("Account Created!")
    login_page.click_continue()
    expect(login_page.logged_in_as()).to_contain_text(user["name"])

    login_page.click_cart()
    cart_page.click_proceed_to_checkout()

    checkout_page = CheckoutPage(home_page.page)
    _assert_address_box_matches_user(checkout_page.delivery_address_box(), user)
    checkout_page.fill_order_comment(PAYMENT_DATA["comment"])
    checkout_page.click_place_order()

    checkout_page.fill_payment_details(PAYMENT_DATA)
    checkout_page.click_pay_and_confirm()
    expect(checkout_page.order_placed_heading()).to_have_text("Order Placed!")

    checkout_page.click_delete_account()
    expect(login_page.account_deleted_heading()).to_have_text("Account Deleted!")
    login_page.click_continue()


def test_case_15_place_order_register_before_checkout(home_page):
    user = {**REGISTER_USER, "email": generate_unique_email()}

    home_page.click_signup_login()
    login_page = LoginPage(home_page.page)
    login_page.register_new_account(user)
    expect(login_page.account_created_heading()).to_have_text("Account Created!")
    login_page.click_continue()
    expect(login_page.logged_in_as()).to_contain_text(user["name"])

    home_page.add_product_from_home(0)
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    expect(cart_page.page).to_have_url(re.compile(r".*/view_cart"))
    cart_page.click_proceed_to_checkout()

    checkout_page = CheckoutPage(home_page.page)
    _assert_address_box_matches_user(checkout_page.delivery_address_box(), user)
    checkout_page.fill_order_comment(PAYMENT_DATA["comment"])
    checkout_page.click_place_order()

    checkout_page.fill_payment_details(PAYMENT_DATA)
    checkout_page.click_pay_and_confirm()
    expect(checkout_page.order_placed_heading()).to_have_text("Order Placed!")

    checkout_page.click_delete_account()
    expect(login_page.account_deleted_heading()).to_have_text("Account Deleted!")
    login_page.click_continue()


def test_case_16_place_order_login_before_checkout(home_page):
    valid_user = LOGIN_DATA["valid_user"]

    home_page.click_signup_login()
    login_page = LoginPage(home_page.page)
    login_page.login(valid_user["email"], valid_user["password"])
    expect(login_page.logged_in_as()).to_contain_text(valid_user["name"])

    home_page.add_product_from_home(0)
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    expect(cart_page.page).to_have_url(re.compile(r".*/view_cart"))
    cart_page.click_proceed_to_checkout()

    checkout_page = CheckoutPage(home_page.page)
    expect(checkout_page.delivery_address_box()).to_be_visible()
    expect(checkout_page.billing_address_box()).to_be_visible()
    checkout_page.fill_order_comment(PAYMENT_DATA["comment"])
    checkout_page.click_place_order()

    checkout_page.fill_payment_details(PAYMENT_DATA)
    checkout_page.click_pay_and_confirm()
    expect(checkout_page.order_placed_heading()).to_have_text("Order Placed!")


def test_case_23_verify_address_details_in_checkout_page(home_page):
    user = {**REGISTER_USER, "email": generate_unique_email()}

    home_page.click_signup_login()
    login_page = LoginPage(home_page.page)
    login_page.register_new_account(user)
    expect(login_page.account_created_heading()).to_have_text("Account Created!")
    login_page.click_continue()
    expect(login_page.logged_in_as()).to_contain_text(user["name"])

    home_page.add_product_from_home(0)
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    expect(cart_page.page).to_have_url(re.compile(r".*/view_cart"))
    cart_page.click_proceed_to_checkout()

    checkout_page = CheckoutPage(home_page.page)
    _assert_address_box_matches_user(checkout_page.delivery_address_box(), user)
    _assert_address_box_matches_user(checkout_page.billing_address_box(), user)

    checkout_page.click_delete_account()
    expect(login_page.account_deleted_heading()).to_have_text("Account Deleted!")
    login_page.click_continue()


def test_case_24_download_invoice_after_purchase_order(home_page, tmp_path):
    user = {**REGISTER_USER, "email": generate_unique_email()}

    home_page.add_product_from_home(0)
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    expect(cart_page.page).to_have_url(re.compile(r".*/view_cart"))
    cart_page.click_proceed_to_checkout()
    cart_page.click_register_login_in_modal()

    login_page = LoginPage(home_page.page)
    login_page.register_new_account(user)
    expect(login_page.account_created_heading()).to_have_text("Account Created!")
    login_page.click_continue()
    expect(login_page.logged_in_as()).to_contain_text(user["name"])

    login_page.click_cart()
    cart_page.click_proceed_to_checkout()

    checkout_page = CheckoutPage(home_page.page)
    _assert_address_box_matches_user(checkout_page.delivery_address_box(), user)
    checkout_page.fill_order_comment(PAYMENT_DATA["comment"])
    checkout_page.click_place_order()

    checkout_page.fill_payment_details(PAYMENT_DATA)
    checkout_page.click_pay_and_confirm()
    expect(checkout_page.order_placed_heading()).to_have_text("Order Placed!")

    invoice_file = tmp_path / "invoice.txt"
    checkout_page.download_invoice(str(invoice_file))
    assert os.path.exists(invoice_file) and os.path.getsize(invoice_file) > 0

    checkout_page.click_continue()
    checkout_page.click_delete_account()
    expect(login_page.account_deleted_heading()).to_have_text("Account Deleted!")
    login_page.click_continue()
