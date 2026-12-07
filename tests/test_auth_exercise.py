import re
from playwright.sync_api import expect
from data.file_data import LOGIN_DATA, REGISTER_USER, generate_unique_email
from pages.logout_pages import LogoutPage

def test_case_00_login_valid_user(login_page):
    expect(login_page.login_heading()).to_have_text("Login to your account")
    login_page.login(
        LOGIN_DATA["valid_user"]["email"],
        LOGIN_DATA["valid_user"]["password"],
    )

    expect(login_page.logged_in_as()).to_contain_text(LOGIN_DATA["valid_user"]["name"])

def test_case_01_register_user(login_page):
    user = {**REGISTER_USER, "email": generate_unique_email()}

    expect(login_page.new_user_signup_heading()).to_have_text("New User Signup!")
    login_page.start_signup(user["name"], user["email"])

    expect(login_page.enter_account_info_heading()).to_be_visible()
    login_page.fill_account_registration(user)
    login_page.click_create_account()

    expect(login_page.account_created_heading()).to_have_text("Account Created!")
    login_page.click_continue()
    expect(login_page.logged_in_as()).to_contain_text(user["name"])

    login_page.click_delete_account()
    expect(login_page.account_deleted_heading()).to_have_text("Account Deleted!")
    login_page.click_continue()


def test_case_02_login_user_with_correct_email_and_password(login_page, registered_user):
    expect(login_page.login_heading()).to_have_text("Login to your account")
    login_page.login(registered_user["email"], registered_user["password"])

    expect(login_page.logged_in_as()).to_contain_text(registered_user["name"])

    login_page.click_delete_account()
    expect(login_page.account_deleted_heading()).to_have_text("Account Deleted!")


def test_case_03_login_user_with_incorrect_email_and_password(login_page):
    expect(login_page.login_heading()).to_have_text("Login to your account")
    login_page.login(
        LOGIN_DATA["invalid_user"]["email"],
        LOGIN_DATA["invalid_user"]["password"],
    )

    expect(login_page.login_error_message()).to_have_text(
        LOGIN_DATA["invalid_user"]["error_message"]
    )


def test_case_04_logout_user(login):
    logout_page = LogoutPage(login)
    logout_page.click_button_logout()

    expect(login).to_have_url(re.compile(r".*/login"))
    expect(logout_page.login_heading()).to_have_text("Login to your account")


def test_case_05_register_user_with_existing_email(login_page, registered_user):
    expect(login_page.new_user_signup_heading()).to_have_text("New User Signup!")
    login_page.start_signup(registered_user["name"], registered_user["email"])

    expect(login_page.signup_error_message()).to_have_text(
        LOGIN_DATA["existing_email_error"]
    )

