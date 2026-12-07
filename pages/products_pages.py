from locators.file_locator import locator
from pages.base_page import BasePage


class ProductsPage(BasePage):
    def heading(self):
        return self.page.locator(locator.products_page_heading)

    def products_list(self):
        return self.page.locator(locator.products_list)

    def search_product(self, keyword):
        self.page.locator(locator.search_product_input).fill(keyword)
        self.click_and_handle_ads(locator.search_product_button)

    def click_view_product(self, index=0):
        link = self.page.locator(locator.view_product_links).nth(index)
        link.scroll_into_view_if_needed()
        link.click()
        self.close_ads(timeout=1000)

    def hover_and_add_to_cart(self, index=0):
        card = self.page.locator(locator.products_list).nth(index)
        card.scroll_into_view_if_needed()
        card.hover()
        overlay_btn = card.locator(locator.product_overlay_add_to_cart)
        if overlay_btn.is_visible():
            overlay_btn.click()
        else:
            card.locator(locator.product_card_add_to_cart).first.click()

    def add_all_visible_products_to_cart(self, limit=3):
        total = min(self.products_list().count(), limit)
        for idx in range(total):
            self.hover_and_add_to_cart(idx)
            self.click_continue_shopping()

    def click_continue_shopping(self):
        self.page.locator(locator.modal_continue_shopping_button).click()

    def click_view_cart(self):
        self.page.locator(locator.modal_view_cart_link).click()
        self.close_ads(timeout=1000)

    # --- Brands ---
    def brands_sidebar(self):
        return self.page.locator(locator.brands_sidebar)

    def click_brand_by_index(self, index=0):
        brand_link = self.page.locator(locator.brands_links).nth(index)
        brand_link.scroll_into_view_if_needed()
        brand_link.click()
        self.close_ads(timeout=1000)

    # --- Product Detail ---
    def detail_name(self):
        return self.page.locator(locator.product_detail_name)

    def detail_category(self):
        return self.page.locator(locator.product_detail_category)

    def detail_price(self):
        return self.page.locator(locator.product_detail_price)

    def detail_availability(self):
        return self.page.locator(locator.product_detail_availability)

    def detail_condition(self):
        return self.page.locator(locator.product_detail_condition)

    def detail_brand(self):
        return self.page.locator(locator.product_detail_brand)

    def set_quantity(self, qty):
        qty_input = self.page.locator(locator.product_quantity_input)
        qty_input.fill(str(qty))

    def click_detail_add_to_cart(self):
        self.page.locator(locator.product_detail_add_to_cart).click()

    # --- Review ---
    def review_heading(self):
        return self.page.locator(locator.review_heading)

    def submit_review(self, name, email, review):
        self.page.locator(locator.review_name_input).fill(name)
        self.page.locator(locator.review_email_input).fill(email)
        self.page.locator(locator.review_textarea).fill(review)
        self.page.locator(locator.review_submit_button).click()

    def review_success_alert(self):
        return self.page.locator(locator.review_success_alert)
