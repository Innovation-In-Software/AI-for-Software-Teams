"""Inventory lookups for FreshCart stores."""

import random


def make_sample_inventory(count=10000, seed=7):
    """Return a list of fake products for testing and demos."""
    rng = random.Random(seed)
    aisles = ["Produce", "Dairy", "Bakery", "Pantry", "Frozen", "Snacks"]
    return [
        {
            "sku": f"SKU-{n:05d}",
            "name": f"Sample product {n}",
            "aisle": rng.choice(aisles),
            "price": round(rng.uniform(0.99, 19.99), 2),
            "quantity": rng.randint(0, 40),
        }
        for n in range(count)
    ]


def make_sample_order_lines(inventory, count=3000, seed=11):
    """Return a list of fake order lines that point at products in the inventory."""
    rng = random.Random(seed)
    return [
        {"sku": rng.choice(inventory)["sku"], "quantity": rng.randint(1, 4)}
        for _ in range(count)
    ]


def find_product(sku, inventory):
    """Return the product with this SKU, or None if it is not in the inventory."""
    for product in inventory:
        if product["sku"] == sku:
            return product
    return None


def build_pick_list(order_lines, inventory):
    """Return pick list rows for the warehouse, plus SKUs that cannot be filled.

    Each row has the SKU, product name, aisle, and quantity to pick.
    """
    pick_list = []
    short = []
    for line in order_lines:
        matched = None
        for product in inventory:
            if product["sku"] == line["sku"]:
                matched = product
        if matched is None or matched["quantity"] < line["quantity"]:
            short.append(line["sku"])
            continue
        pick_list.append(
            {
                "sku": matched["sku"],
                "name": matched["name"],
                "aisle": matched["aisle"],
                "quantity": line["quantity"],
            }
        )
    return pick_list, short
