from dataclasses import dataclass


@dataclass
class LineItem:
    sku: str
    quantity: int
    unit_price: float

    def line_total(self) -> float:
        return self.quantity * self.unit_price


class Cart:
    def __init__(self, catalog, inventory=None):
        self.catalog = catalog
        self.inventory = inventory
        self.items = {}

    def add_item(self, sku: str, quantity: int):
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError('quantity must be an integer > 0')

        product = self.catalog.get_by_sku(sku)
        if product is None:
            raise ValueError('product not found in catalog')

        new_quantity = quantity
        if sku in self.items:
            new_quantity += self.items[sku].quantity

        if self.inventory is not None:
            available = self.inventory.getAvailable(sku)
            if new_quantity > available:
                raise ValueError('insufficient inventory')

        self.items[sku] = LineItem(sku=sku, quantity=new_quantity, unit_price=product.price)

    def remove_item(self, sku: str):
        self.items.pop(sku, None)

    def subtotal(self) -> float:
        return sum(item.line_total() for item in self.items.values())

    def get_items(self):
        return list(self.items.values())
