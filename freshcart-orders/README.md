# freshcart-orders

Order service code for the FreshCart grocery delivery app. It prices carts, works out delivery fees, and builds warehouse pick lists.

FreshCart is a fictional company. All data and keys in this repo are fake.

## Modules

| File | What it does |
|---|---|
| `cart.py` | Shopping cart and checkout summary |
| `pricing.py` | Promo codes, tax, and order totals |
| `delivery.py` | Delivery fees and delivery windows |
| `inventory.py` | Product lookups and warehouse pick lists |
| `config.py` | Settings such as tax rate and promo codes |

## Business rules

- Promo codes take a percentage off the subtotal before tax.
- Sales tax is 8% of the discounted subtotal.
- Delivery fees are not taxed or discounted.
- Orders over $50 get free standard delivery.
- FreshCart+ members pay a reduced standard delivery fee.
- Express delivery always has an extra charge.

## Run it

Python 3.11 or later.

```bash
python cart.py
```

## Tests

There are no tests yet.

```bash
pip install -r requirements.txt
python -m pytest
```
