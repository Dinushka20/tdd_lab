from src.product import Product


class Catalog:
    def __init__(self):
        self._products = {}

    def add_product(self, product: Product):
        self._products[product.sku] = product

    def get_by_sku(self, sku: str):
        return self._products.get(sku)
