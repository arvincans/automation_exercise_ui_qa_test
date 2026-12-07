from locators.file_locator import locator
from pages.base_page import BasePage


class CartPage(BasePage):
    def cart_table(self):
        return self.page.locator(locator.cart_table)

    def cart_rows(self):
        return self.page.locator(locator.cart_rows)

    def row_price(self, index=0):
        return self.cart_rows().nth(index).locator(locator.cart_product_price)

    def row_quantity(self, index=0):
        return self.cart_rows().nth(index).locator(locator.cart_product_quantity)

    def row_total(self, index=0):
        return self.cart_rows().nth(index).locator(locator.cart_product_total)

    def remove_product(self, index=0):
        self.cart_rows().nth(index).locator(locator.cart_delete_button).click()

    def empty_cart_message(self):
        return self.page.locator(locator.empty_cart_message)

    def click_proceed_to_checkout(self):
        self.click_and_handle_ads(locator.proceed_to_checkout_button)

    def click_register_login_in_modal(self):
        self.click_and_handle_ads(locator.checkout_modal_register_login)
