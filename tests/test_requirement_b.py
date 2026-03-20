import pytest
from src.product import Product
from src.catalog import Catalog
from src.cart import Cart


def build_catalog():
    catalog = Catalog()
    catalog.add_product(Product(sku='SKU1', name='Keyboard', price=5000))
    catalog.add_product(Product(sku='SKU2', name='Mouse', price=2500))
    return catalog


def test_adding_product_not_in_catalog_raises_error():
    cart = Cart(build_catalog())
    with pytest.raises(ValueError, match='product not found in catalog'):
        cart.add_item('UNKNOWN', 1)


def test_quantity_must_be_integer_greater_than_zero():
    cart = Cart(build_catalog())
    with pytest.raises(ValueError, match='quantity must be an integer > 0'):
        cart.add_item('SKU1', 0)


def test_remove_item_deletes_it_from_cart():
    cart = Cart(build_catalog())
    cart.add_item('SKU1', 1)
    cart.remove_item('SKU1')
    assert cart.get_items() == []


def test_total_sums_price_times_quantity():
    cart = Cart(build_catalog())
    cart.add_item('SKU1', 2)
    cart.add_item('SKU2', 3)
    assert cart.subtotal() == 17500
