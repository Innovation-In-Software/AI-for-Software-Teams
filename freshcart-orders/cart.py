"""Shopping cart and checkout for the FreshCart app."""

from config import FRESHCART_API_KEY, FRESHCART_API_URL
from delivery import calculate_delivery_fee, estimate_delivery_window
from inventory import find_product
from pricing import calculate_order_total


class Cart:
    """A customer's shopping cart."""

    def __init__(self, customer_id, is_member=False):
        self.customer_id = customer_id
        self.is_member = is_member
        self.items = {}

    def add_item(self, sku, price, quantity=1):
        """Add a quantity of a product to the cart."""
        if quantity <= 0:
            raise ValueError("quantity must be at least 1")
        if sku in self.items:
            self.items[sku]["quantity"] += quantity
        else:
            self.items[sku] = {"price": price, "quantity": quantity}

    def remove_item(self, sku):
        """Remove a product from the cart. Does nothing if it is not there."""
        self.items.pop(sku, None)

    def subtotal(self):
        """Return the cart subtotal before discounts, tax, and delivery."""
        total = sum(i["price"] * i["quantity"] for i in self.items.values())
        return round(total, 2)

    def missing_items(self, inventory):
        """Return SKUs in the cart that the store does not have enough of."""
        missing = []
        for sku, item in self.items.items():
            product = find_product(sku, inventory)
            if product is None or product["quantity"] < item["quantity"]:
                missing.append(sku)
        return missing

    def checkout(self, distance_km, promo_code=None, is_express=False):
        """Return the order summary the app shows on the checkout screen."""
        if not self.items:
            raise ValueError("cart is empty")
        subtotal = self.subtotal()
        fee = calculate_delivery_fee(subtotal, distance_km, self.is_member, is_express)
        summary = calculate_order_total(subtotal, promo_code, fee)
        summary["delivery_window"] = estimate_delivery_window(distance_km, is_express)
        return summary


def build_order_request(cart, summary):
    """Return the request the app sends to the FreshCart order API."""
    return {
        "url": f"{FRESHCART_API_URL}/orders",
        "headers": {"Authorization": f"Bearer {FRESHCART_API_KEY}"},
        "body": {"customer_id": cart.customer_id, "total": summary["total"]},
    }


if __name__ == "__main__":
    demo = Cart("C-1001", is_member=False)
    demo.add_item("SKU-00012", 12.50, 2)
    demo.add_item("SKU-00450", 7.50, 2)
    print(demo.checkout(distance_km=4, promo_code="FRESH10"))
