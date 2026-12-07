from locators.file_locator import locator
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def delivery_address_box(self):
        return self.page.locator(locator.delivery_address_box)

    def billing_address_box(self):
        return self.page.locator(locator.billing_address_box)

    def fill_order_comment(self, comment):
        self.page.locator(locator.order_comment_textarea).fill(comment)

    def click_place_order(self):
        self.click_and_handle_ads(locator.place_order_button)

    def fill_payment_details(self, payment_data):
        self.page.locator(locator.payment_name_input).fill(payment_data["name_on_card"])
        self.page.locator(locator.payment_card_number_input).fill(payment_data["card_number"])
        self.page.locator(locator.payment_cvc_input).fill(payment_data["cvc"])
        self.page.locator(locator.payment_expiry_month_input).fill(payment_data["expiry_month"])
        self.page.locator(locator.payment_expiry_year_input).fill(payment_data["expiry_year"])

    def click_pay_and_confirm(self):
        self.click_and_handle_ads(locator.pay_and_confirm_button)

    def order_placed_heading(self):
        return self.page.locator(locator.order_placed_heading)

    def order_placed_message(self):
        return self.page.locator(locator.order_placed_message)

    def download_invoice(self, save_path=None):
        with self.page.expect_download() as download_info:
            self.page.locator(locator.download_invoice_button).click()
        download = download_info.value
        if save_path:
            download.save_as(save_path)
        return download

    def click_continue(self):
        self.click_and_handle_ads(locator.continue_button)
