import re
from playwright.sync_api import expect
from data.file_data import REVIEW_DATA, SEARCH_DATA
from pages.products_pages import ProductsPage


def test_case_08_verify_all_products_and_product_detail_page(home_page):
    home_page.click_products()
    products_page = ProductsPage(home_page.page)

    expect(products_page.page).to_have_url(re.compile(r".*/products"))
    expect(products_page.heading()).to_have_text("All Products")
    assert products_page.products_list().count() > 0

    products_page.click_view_product(0)
    expect(products_page.page).to_have_url(re.compile(r".*/product_details/\d+"))
    expect(products_page.detail_name()).to_be_visible()
    expect(products_page.detail_category()).to_be_visible()
    expect(products_page.detail_price()).to_be_visible()
    expect(products_page.detail_availability()).to_be_visible()
    expect(products_page.detail_condition()).to_be_visible()
    expect(products_page.detail_brand()).to_be_visible()


def test_case_09_search_product(home_page):
    home_page.click_products()
    products_page = ProductsPage(home_page.page)

    expect(products_page.heading()).to_have_text("All Products")
    products_page.search_product(SEARCH_DATA["keyword"])

    expect(products_page.heading()).to_have_text("Searched Products")
    assert products_page.products_list().count() > 0


def test_case_18_view_category_products(home_page):
    expect(home_page.categories_sidebar()).to_be_visible()
    home_page.click_category_women()
    home_page.click_women_tops()

    products_page = ProductsPage(home_page.page)
    expect(products_page.heading()).to_have_text(
        re.compile(r"Women\s*-\s*Tops Products", re.IGNORECASE)
    )

    home_page.click_category_men()
    home_page.click_men_tshirts()
    expect(products_page.heading()).to_have_text(
        re.compile(r"Men\s*-\s*Tshirts Products", re.IGNORECASE)
    )


def test_case_19_view_and_cart_brand_products(home_page):
    home_page.click_products()
    products_page = ProductsPage(home_page.page)

    expect(products_page.brands_sidebar()).to_be_visible()
    products_page.click_brand_by_index(0)
    expect(products_page.page).to_have_url(re.compile(r".*/brand_products/.*"))
    assert products_page.products_list().count() > 0

    products_page.click_brand_by_index(1)
    expect(products_page.page).to_have_url(re.compile(r".*/brand_products/.*"))
    assert products_page.products_list().count() > 0


def test_case_21_add_review_on_product(home_page):
    home_page.click_products()
    products_page = ProductsPage(home_page.page)

    expect(products_page.heading()).to_have_text("All Products")
    products_page.click_view_product(0)

    expect(products_page.review_heading()).to_be_visible()
    products_page.submit_review(
        name=REVIEW_DATA["name"],
        email=REVIEW_DATA["email"],
        review=REVIEW_DATA["review"],
    )
    expect(products_page.review_success_alert()).to_contain_text(
        REVIEW_DATA["success_message"]
    )
