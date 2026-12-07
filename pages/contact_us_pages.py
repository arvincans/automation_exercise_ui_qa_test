from locators.file_locator import locator
from pages.base_page import BasePage


class ContactUsPage(BasePage):
    def get_in_touch_heading(self):
        return self.page.locator(locator.get_in_touch_heading)

    def fill_contact_form(self, name, email, subject, message, file_path):
        self.page.locator(locator.contact_name_input).fill(name)
        self.page.locator(locator.contact_email_input).fill(email)
        self.page.locator(locator.contact_subject_input).fill(subject)
        self.page.locator(locator.contact_message_textarea).fill(message)
        self.page.locator(locator.contact_upload_file_input).set_input_files(file_path)

    def click_submit_and_accept_dialog(self):
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.page.locator(locator.contact_submit_button).click()
        self.close_ads(timeout=1000)

    def success_alert(self):
        return self.page.locator(locator.contact_success_alert)

    def click_home_button(self):
        self.click_and_handle_ads(locator.contact_home_button)
