from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float

    def __post_init__(self):
        if not self.sku:
            raise ValueError('sku is required')
        if not self.name:
            raise ValueError('name is required')
        if self.price is None:
            raise ValueError('price is required')
        if self.price < 0:
            raise ValueError('price must be non-negative')
