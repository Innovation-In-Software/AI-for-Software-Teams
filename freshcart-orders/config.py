"""FreshCart order service settings."""

TAX_RATE = 0.08

FREE_DELIVERY_THRESHOLD = 50.00

# Promo codes and the percentage they take off, e.g. 10 means 10% off.
PROMO_CODES = {
    "FRESH10": 10,
    "WELCOME5": 5,
    "VEGGIE15": 15,
}

FRESHCART_API_URL = "https://api.freshcart.example/v1"
FRESHCART_API_KEY = "fc_live_FAKE_DO_NOT_USE_123"
