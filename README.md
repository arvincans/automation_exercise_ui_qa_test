# automation_exercise_ui_test

UI Test Automation untuk website [Automation Exercise](https://www.automationexercise.com/) menggunakan **Python**, **Pytest**, **Playwright**, dan **Allure** dengan arsitektur **Page Object Model (POM)**.

Mencakup seluruh **26 Test Case** dari `https://www.automationexercise.com/test_cases`, termasuk fitur **close ads** menggunakan locator `#dismiss-button-element`.

## Struktur Folder

```text
automation_exercise_ui_test/
├── conftest.py
├── requirements.txt
├── data/
│   ├── file_data.py
│   └── sample_upload.txt
├── fixtures/
│   ├── browser.py
│   └── login.py
├── locators/
│   └── file_locator.py
├── pages/
│   ├── base_page.py
│   ├── home_pages.py
│   ├── login_pages.py
│   ├── logout_pages.py
│   ├── contact_us_pages.py
│   ├── products_pages.py
│   ├── cart_pages.py
│   └── checkout_pages.py
├── tests/
│   ├── test_auth_exercise.py
│   ├── test_navigation_exercise.py
│   ├── test_products_exercise.py
│   ├── test_cart_exercise.py
│   └── test_checkout_exercise.py
└── utils/
    └── config.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
playwright install chromium
python -m pytest -v
```

Untuk menjalankan dengan Allure report:

```bash
python -m pytest --alluredir=allure-results
allure serve allure-results
```
