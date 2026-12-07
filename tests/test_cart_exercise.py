import re
from playwright.sync_api import expect
from data.file_data import SEARCH_DATA
from pages.cart_pages import CartPage
from pages.login_pages import LoginPage
from pages.products_pages import ProductsPage


def test_case_12_add_products_in_cart(home_page):
    home_page.click_products()
    products_page = ProductsPage(home_page.page)

    products_page.hover_and_add_to_cart(0)
    products_page.click_continue_shopping()

    products_page.hover_and_add_to_cart(1)
    products_page.click_view_cart()

    cart_page = CartPage(home_page.page)
    expect(cart_page.cart_rows()).to_have_count(2)

    for idx in range(2):
        expect(cart_page.row_price(idx)).to_be_visible()
        expect(cart_page.row_quantity(idx)).to_have_text("1")
        expect(cart_page.row_total(idx)).to_be_visible()


def test_case_13_verify_product_quantity_in_cart(home_page):
    home_page.click_view_product_from_home(0)
    products_page = ProductsPage(home_page.page)

    expect(products_page.page).to_have_url(re.compile(r".*/product_details/\d+"))
    products_page.set_quantity(4)
    products_page.click_detail_add_to_cart()
    products_page.click_view_cart()

    cart_page = CartPage(home_page.page)
    expect(cart_page.cart_rows()).to_have_count(1)
    expect(cart_page.row_quantity(0)).to_have_text("4")


def test_case_17_remove_products_from_cart(home_page):
    home_page.add_product_from_home(0)
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    expect(cart_page.page).to_have_url(re.compile(r".*/view_cart"))
    expect(cart_page.cart_rows()).to_have_count(1)

    cart_page.remove_product(0)
    expect(cart_page.empty_cart_message()).to_be_visible()


def test_case_20_search_products_and_verify_cart_after_login(home_page, registered_user):
    home_page.click_products()
    products_page = ProductsPage(home_page.page)

    expect(products_page.heading()).to_have_text("All Products")
    products_page.search_product(SEARCH_DATA["keyword"])

    expect(products_page.heading()).to_have_text("Searched Products")
    assert products_page.products_list().count() > 0

    products_page.add_all_visible_products_to_cart(limit=2)
    products_page.click_cart()

    cart_page = CartPage(home_page.page)
    initial_count = cart_page.cart_rows().count()
    assert initial_count > 0

    cart_page.click_signup_login()
    login_page = LoginPage(home_page.page)
    login_page.login(registered_user["email"], registered_user["password"])
    expect(login_page.logged_in_as()).to_contain_text(registered_user["name"])

    login_page.click_cart()
    expect(cart_page.cart_rows()).to_have_count(initial_count)


def test_case_22_add_to_cart_from_recommended_items(home_page):
    home_page.scroll_to_bottom()
    expect(home_page.recommended_items_heading()).to_be_visible()

    home_page.add_recommended_item_to_cart()
    home_page.click_view_cart_in_modal()

    cart_page = CartPage(home_page.page)
    assert cart_page.cart_rows().count() >= 1
