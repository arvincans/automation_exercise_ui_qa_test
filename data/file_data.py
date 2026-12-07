import os
import uuid
from datetime import datetime


def generate_unique_email(prefix="arvin"):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    rand = uuid.uuid4().hex[:6]
    return f"{prefix}_{ts}_{rand}@example.com"


REGISTER_USER = {
    "title": "Mr",
    "name": "ARVIN TEST",
    "email": generate_unique_email(),
    "password": "Password123!",
    "day": "10",
    "month": "5",
    "year": "1995",
    "first_name": "Arvin",
    "last_name": "Test",
    "company": "TEST QA",
    "address1": "Jl. Sudirman No. 10",
    "address2": "Suite 200",
    "country": "Singapore",
    "state": "Central",
    "city": "Singapore",
    "zipcode": "123456",
    "mobile_number": "081234567890",
}

LOGIN_DATA = {
    "invalid_user": {
        "email": "invalid_not_exist_user@example.com",
        "password": "WrongPassword123!",
        "error_message": "Your email or password is incorrect!",
    },
    "valid_user": {
        "title": "Mr",
        "name": "ARVIN TEST",
        "email": "TESTINGARVIN@example.com",
        "password": "Password123!",
    },
    "existing_email_error": "Email Address already exist!",
}

CONTACT_US_DATA = {
    "name": "ARVIN TEST",
    "email": "TESTINGARVIN@example.com",
    "subject": "TESTING ISI SUBJECT",
    "message": "Halo, SAYA ISENG TES AJA SIH.",
    "upload_file": os.path.join(os.path.dirname(__file__), "sample_upload.txt"),
    "success_message": "Success! Your details have been submitted successfully.",
}

SUBSCRIPTION_DATA = {
    "email": "TESTINGARVIN@example.com",
    "success_message": "You have been successfully subscribed!",
}

SEARCH_DATA = {
    "keyword": "Top",
}

REVIEW_DATA = {
    "name": "ARVIN TEST",
    "email": "TESTINGARVIN@example.com",
    "review": "Produk sangat bagus, TAPI BOONG KARENA SAYA TES DOANG.",
    "success_message": "Thank you for your review.",
}

PAYMENT_DATA = {
    "name_on_card": "ARVIN TEST",
    "card_number": "4111111111111111",
    "cvc": "311",
    "expiry_month": "12",
    "expiry_year": "2030",
    "comment": "Bisa cepat dikirimnya, karena saya hanya iseng tes aja.",
    "success_message": "Your order has been placed successfully!",
}
