import pytest
from src.product import Product
from src.catalog import Catalog


def test_create_product_requires_non_negative_price():
    with pytest.raises(ValueError, match='price must be non-negative'):
        Product(sku='SKU1', name='Mouse', price=-10)


def test_catalog_can_add_and_get_product_by_sku():
    catalog = Catalog()
    product = Product(sku='SKU1', name='Mouse', price=2500)
    catalog.add_product(product)

    found = catalog.get_by_sku('SKU1')

    assert found == product


def test_missing_sku_returns_none():
    catalog = Catalog()
    assert catalog.get_by_sku('MISSING') is None
