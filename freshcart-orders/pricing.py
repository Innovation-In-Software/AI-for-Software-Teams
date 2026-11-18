"""Pricing rules for FreshCart orders: promo codes, tax, and totals."""

from config import PROMO_CODES, TAX_RATE


def get_discount_percent(promo_code):
    """Return the discount percent for a promo code, or 0 if the code is unknown.

    Codes are not case sensitive, so "fresh10" works the same as "FRESH10".
    """
    if not promo_code:
        return 0
    return PROMO_CODES.get(promo_code.strip().upper(), 0)


def calculate_tax(amount):
    """Return the sales tax on an amount, rounded to cents."""
    return round(amount * TAX_RATE, 2)


def calculate_order_total(subtotal, promo_code=None, delivery_fee=0.0):
    """Return a price breakdown for an order.

    Business rule: the promo discount comes off the subtotal BEFORE tax,
    so tax is charged on the discounted subtotal. Delivery is not taxed
    and is never discounted.

    Returns a dict with subtotal, discount, tax, delivery_fee, and total.
    """
    percent = get_discount_percent(promo_code)
    discount = round(subtotal * percent / 100, 2)
    tax = calculate_tax(subtotal)
    total = subtotal + tax - discount + delivery_fee
    return {
        "subtotal": round(subtotal, 2),
        "discount": discount,
        "tax": tax,
        "delivery_fee": round(delivery_fee, 2),
        "total": round(total, 2),
    }
