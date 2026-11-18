"""Delivery fee rules for FreshCart orders."""


def calculate_delivery_fee(subtotal, distance_km, is_member, is_express):
    """Return the delivery fee in dollars.

    - Orders over $50 get free standard delivery.
    - FreshCart+ members pay a reduced standard fee.
    - Addresses more than 10 km away pay a long-distance surcharge.
    - Express delivery always adds an express charge.
    """
    fee = 0
    if is_express:
        if subtotal > 50:
            fee = 5.00
        else:
            if is_member:
                if distance_km > 10:
                    fee = 2.49 + 1.50 + 5.00
                else:
                    fee = 2.49 + 5.00
            else:
                if distance_km > 10:
                    fee = 4.99 + 1.50 + 5.00
                else:
                    fee = 4.99 + 5.00
    else:
        if subtotal > 50:
            fee = 0
        else:
            if is_member:
                if distance_km > 10:
                    fee = 2.49 + 1.50
                else:
                    fee = 2.49
            else:
                if distance_km > 10:
                    fee = 4.99 + 1.50
                else:
                    fee = 4.99
    return round(fee, 2)


def estimate_delivery_window(distance_km, is_express):
    """Return the promised delivery window as (earliest, latest) minutes."""
    if is_express:
        return (30, 60)
    if distance_km > 10:
        return (90, 180)
    return (60, 120)
