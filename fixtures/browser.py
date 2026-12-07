import pytest
from playwright.sync_api import sync_playwright
from locators.file_locator import locator
from utils.config import (
    DEFAULT_TIMEOUT,
    HEADLESS,
    HEAVY_LOAD_RETRY_DELAY,
    SLOW_MO,
)

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=SLOW_MO)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()
        page.set_default_timeout(DEFAULT_TIMEOUT)

        if hasattr(page, "add_locator_handler"):
            # Menutup iklan jika overlay #dismiss-button-element muncul saat aksi
            ad_btn = page.locator(locator.close_ads_button)
            page.add_locator_handler(ad_btn, lambda: ad_btn.click(force=True))

            # Menunggu & refresh jika halaman menampilkan heavy load (queue full)
            heavy_load_msg = page.get_by_text(locator.heavy_load_text)

            def _reload_on_heavy_load():
                page.wait_for_timeout(HEAVY_LOAD_RETRY_DELAY * 1000)
                page.reload(wait_until="domcontentloaded")

            page.add_locator_handler(heavy_load_msg, _reload_on_heavy_load)

        yield page
        context.close()
        browser.close()
