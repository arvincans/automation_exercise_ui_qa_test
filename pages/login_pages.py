from locators.file_locator import locator
from pages.base_page import BasePage


class LoginPage(BasePage):
    def new_user_signup_heading(self):
        return self.page.locator(locator.new_user_signup_heading)

    def login_heading(self):
        return self.page.locator(locator.login_heading)

    def fill_signup_name(self, name):
        self.page.locator(locator.signup_name_input).fill(name)

    def fill_signup_email(self, email):
        self.page.locator(locator.signup_email_input).fill(email)

    def click_signup_button(self):
        self.click_and_handle_ads(locator.signup_button)

    def start_signup(self, name, email):
        self.fill_signup_name(name)
        self.fill_signup_email(email)
        self.click_signup_button()

    def signup_error_message(self):
        return self.page.locator(locator.signup_error_message)

    def enter_account_info_heading(self):
        return self.page.locator(locator.enter_account_info_heading)

    def fill_account_registration(self, user):
        if user.get("title", "Mr") == "Mr":
            self.page.locator(locator.title_mr_radio).check()
        else:
            self.page.locator(locator.title_mrs_radio).check()

        self.page.locator(locator.register_password_input).fill(user["password"])
        self.page.locator(locator.register_days_select).select_option(user["day"])
        self.page.locator(locator.register_months_select).select_option(user["month"])
        self.page.locator(locator.register_years_select).select_option(user["year"])

        self.page.locator(locator.newsletter_checkbox).check()
        self.page.locator(locator.special_offers_checkbox).check()

        self.page.locator(locator.first_name_input).fill(user["first_name"])
        self.page.locator(locator.last_name_input).fill(user["last_name"])
        self.page.locator(locator.company_input).fill(user["company"])
        self.page.locator(locator.address1_input).fill(user["address1"])
        self.page.locator(locator.address2_input).fill(user["address2"])
        self.page.locator(locator.country_select).select_option(user["country"])
        self.page.locator(locator.state_input).fill(user["state"])
        self.page.locator(locator.city_input).fill(user["city"])
        self.page.locator(locator.zipcode_input).fill(user["zipcode"])
        self.page.locator(locator.mobile_number_input).fill(user["mobile_number"])

    def click_create_account(self):
        self.click_and_handle_ads(locator.create_account_button)

    def register_new_account(self, user):
        self.start_signup(user["name"], user["email"])
        self.fill_account_registration(user)
        self.click_create_account()

    def account_created_heading(self):
        return self.page.locator(locator.account_created_heading)

    def account_deleted_heading(self):
        return self.page.locator(locator.account_deleted_heading)

    def click_continue(self):
        self.click_and_handle_ads(locator.continue_button)

    def fill_login_email(self, email):
        self.page.locator(locator.login_email_input).fill(email)

    def fill_login_password(self, password):
        self.page.locator(locator.login_password_input).fill(password)

    def click_login_button(self):
        self.click_and_handle_ads(locator.login_button)

    def login(self, email, password):
        self.fill_login_email(email)
        self.fill_login_password(password)
        self.click_login_button()

    def login_error_message(self):
        return self.page.locator(locator.login_error_message)
