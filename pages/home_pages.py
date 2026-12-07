from locators.file_locator import locator
from pages.base_page import BasePage


class HomePage(BasePage):
    def home_slider(self):
        return self.page.locator(locator.home_slider)

    def hero_text(self):
        return self.page.get_by_role("heading", name=locator.home_hero_text).first

    def categories_sidebar(self):
        return self.page.locator(locator.categories_sidebar)

    def click_category_women(self):
        self.page.locator(locator.category_women).click()

    def click_women_dress(self):
        self.click_and_handle_ads(locator.category_women_dress)

    def click_women_tops(self):
        self.click_and_handle_ads(locator.category_women_tops)

    def click_category_men(self):
        self.page.locator(locator.category_men).click()

    def click_men_tshirts(self):
        self.click_and_handle_ads(locator.category_men_tshirts)

    def click_men_jeans(self):
        self.click_and_handle_ads(locator.category_men_jeans)

    def recommended_items_heading(self):
        return self.page.locator(locator.recommended_items_heading)

    def add_recommended_item_to_cart(self):
        self.page.locator(locator.recommended_items_section).scroll_into_view_if_needed()
        self.page.locator(locator.recommended_add_to_cart).first.click()

    def click_view_cart_in_modal(self):
        self.page.locator(locator.modal_view_cart_link).click()
        self.close_ads(timeout=1000)

    def click_continue_shopping_in_modal(self):
        self.page.locator(locator.modal_continue_shopping_button).click()

    def add_product_from_home(self, index=0):
        card = self.page.locator(locator.products_list).nth(index)
        card.scroll_into_view_if_needed()
        card.locator(locator.product_card_add_to_cart).first.click()

    def click_view_product_from_home(self, index=0):
        link = self.page.locator(locator.view_product_links).nth(index)
        link.scroll_into_view_if_needed()
        link.click()
        self.close_ads(timeout=1000)

    def click_scroll_up_arrow(self):
        self.page.locator(locator.scroll_up_arrow).click()

    def test_cases_heading(self):
        return self.page.locator(locator.test_cases_heading)
