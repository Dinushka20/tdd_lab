import pytest
from unittest.mock import Mock
from src.product import Product
from src.catalog import Catalog
from src.cart import Cart


def test_adding_more_than_available_inventory_fails():
    catalog = Catalog()
    catalog.add_product(Product(sku='SKU1', name='Keyboard', price=5000))

    fake_inventory = Mock()
    fake_inventory.getAvailable.return_value = 2

    cart = Cart(catalog, inventory=fake_inventory)

    with pytest.raises(ValueError, match='insufficient inventory'):
        cart.add_item('SKU1', 3)
