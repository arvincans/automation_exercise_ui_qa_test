import pytest
from playwright.sync_api import expect
from data.file_data import REGISTER_USER, generate_unique_email
from pages.home_pages import HomePage
from pages.login_pages import LoginPage
from utils.config import URL_PROD


@pytest.fixture
def home_page(page):
    hp = HomePage(page)
    hp.open(URL_PROD)
    expect(hp.home_slider()).to_be_visible()
    return hp


@pytest.fixture
def login_page(home_page):
    home_page.click_signup_login()
    return LoginPage(home_page.page)


@pytest.fixture
def registered_user(page):
    prev_url = page.url
    user = {**REGISTER_USER, "email": generate_unique_email()}

    lp = LoginPage(page)
    lp.open(URL_PROD + "login")
    lp.register_new_account(user)
    expect(lp.account_created_heading()).to_have_text("Account Created!")
    lp.click_continue()
    lp.click_logout()

    if prev_url and prev_url != "about:blank":
        lp.open(prev_url)

    yield user

    try:
        if lp.logged_in_as().count() > 0 and lp.logged_in_as().first.is_visible(timeout=1000):
            lp.click_delete_account()
            return
        lp.open(URL_PROD + "login")
        lp.login(user["email"], user["password"])
        if lp.logged_in_as().count() > 0 and lp.logged_in_as().first.is_visible(timeout=2000):
            lp.click_delete_account()
    except Exception:
        pass


@pytest.fixture
def login(login_page, registered_user):
    login_page.login(registered_user["email"], registered_user["password"])
    expect(login_page.logged_in_as()).to_contain_text(registered_user["name"])
    return login_page.page
