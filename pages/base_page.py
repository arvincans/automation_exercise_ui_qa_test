from locators.file_locator import locator
from utils.config import (
    ADS_TIMEOUT,
    HEAVY_LOAD_MAX_RETRIES,
    HEAVY_LOAD_RETRY_DELAY,
)


class BasePage:
    def __init__(self, page):
        self.page = page

    def is_heavy_load(self):
        """Mengecek apakah halaman sedang menampilkan pesan heavy load (queue full)."""
        try:
            heavy_load = self.page.get_by_text(locator.heavy_load_text)
            if heavy_load.count() > 0 and heavy_load.first.is_visible(timeout=500):
                return True
        except Exception:
            pass
        return False

    def handle_heavy_load(
        self,
        max_retries=HEAVY_LOAD_MAX_RETRIES,
        delay=HEAVY_LOAD_RETRY_DELAY,
    ):
        """Refresh halaman otomatis jika muncul 'This website is under heavy load (queue full)'."""
        for _ in range(max_retries):
            if not self.is_heavy_load():
                return False
            self.page.wait_for_timeout(delay * 1000)
            self.page.reload(wait_until="domcontentloaded")
        return self.is_heavy_load()

    def open(self, url):
        self.page.goto(url, wait_until="domcontentloaded")
        self.handle_heavy_load()
        self.close_ads()

    def close_ads(self, timeout=ADS_TIMEOUT):
        """Menutup iklan pop-up / vignette dengan locator id #dismiss-button-element."""
        # Cek langsung pada dokumen utama
        try:
            ad_btn = self.page.locator(locator.close_ads_button)
            if ad_btn.count() > 0 and ad_btn.first.is_visible(timeout=timeout):
                ad_btn.first.click(force=True)
                return True
        except Exception:
            pass

        # Cek juga di dalam iframe (iklan Google Vignette sering berada di dalam iframe)
        for frame in self.page.frames:
            if frame == self.page.main_frame:
                continue
            try:
                frame_ad_btn = frame.locator(locator.close_ads_button)
                if frame_ad_btn.count() > 0 and frame_ad_btn.first.is_visible(timeout=500):
                    frame_ad_btn.first.click(force=True)
                    return True
            except Exception:
                continue
        return False

    def click_and_handle_ads(self, selector):
        self.handle_heavy_load()
        self.close_ads(timeout=500)
        self.page.locator(selector).first.click()
        self.handle_heavy_load()
        self.close_ads(timeout=1000)

    def logged_in_as(self):
        return self.page.locator(locator.logged_in_as)

    def click_home(self):
        self.click_and_handle_ads(locator.nav_home)

    def click_products(self):
        self.click_and_handle_ads(locator.nav_products)

    def click_cart(self):
        self.click_and_handle_ads(locator.nav_cart)

    def click_signup_login(self):
        self.click_and_handle_ads(locator.nav_signup_login)

    def click_logout(self):
        self.click_and_handle_ads(locator.nav_logout)

    def click_delete_account(self):
        self.click_and_handle_ads(locator.nav_delete_account)

    def click_test_cases(self):
        self.click_and_handle_ads(locator.nav_test_cases)

    def click_contact_us(self):
        self.click_and_handle_ads(locator.nav_contact_us)

    def scroll_to_bottom(self):
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    def scroll_to_top(self):
        self.page.evaluate("window.scrollTo(0, 0)")

    def subscribe(self, email):
        self.scroll_to_bottom()
        self.page.locator(locator.subscription_email_input).fill(email)
        self.page.locator(locator.subscription_submit_button).click()

    def subscription_heading(self):
        return self.page.locator(locator.subscription_heading)

    def subscription_success_alert(self):
        return self.page.locator(locator.subscription_success_alert)
