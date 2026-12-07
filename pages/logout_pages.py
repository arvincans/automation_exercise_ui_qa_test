from locators.file_locator import locator
from pages.base_page import BasePage


class LogoutPage(BasePage):
    def click_button_logout(self):
        self.click_logout()

    def login_heading(self):
        return self.page.locator(locator.login_heading)

    def delete_account(self):
        self.click_delete_account()

    def account_deleted_heading(self):
        return self.page.locator(locator.account_deleted_heading)

    def click_continue(self):
        self.click_and_handle_ads(locator.continue_button)
