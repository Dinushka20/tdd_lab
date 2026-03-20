from src.product import Product
from src.catalog import Catalog
from src.cart import Cart
from src.discounts import BulkDiscountRule, DiscountEngine, OrderDiscountRule


def make_cart(price=100, quantity=10):
    catalog = Catalog()
    catalog.add_product(Product(sku='SKU1', name='Cable', price=price))
    cart = Cart(catalog)
    cart.add_item('SKU1', quantity)
    return cart


def test_bulk_discount_applies_ten_percent_for_single_sku_quantity_ten_or_more():
    cart = make_cart(price=100, quantity=10)
    engine = DiscountEngine([BulkDiscountRule()])
    assert engine.total_discount(cart) == 100
    assert engine.final_total(cart) == 900


def test_order_discount_applies_five_percent_when_subtotal_at_least_1000():
    cart = make_cart(price=200, quantity=5)
    engine = DiscountEngine([OrderDiscountRule()])
    assert cart.subtotal() == 1000
    assert engine.total_discount(cart) == 50
    assert engine.final_total(cart) == 950


def test_bulk_and_order_discount_can_work_together():
    cart = make_cart(price=120, quantity=10)
    engine = DiscountEngine([BulkDiscountRule(), OrderDiscountRule()])
    assert cart.subtotal() == 1200
    assert engine.total_discount(cart) == 174
    assert engine.final_total(cart) == 1026
