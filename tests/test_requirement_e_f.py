from unittest.mock import Mock
from src.product import Product
from src.catalog import Catalog
from src.cart import Cart
from src.discounts import BulkDiscountRule, DiscountEngine, OrderDiscountRule
from src.checkout import CheckoutService


class FakeOrderRepository:
    def __init__(self):
        self.saved_orders = []

    def save(self, order):
        self.saved_orders.append(order)


def build_cart():
    catalog = Catalog()
    catalog.add_product(Product(sku='SKU1', name='Keyboard', price=600))
    cart = Cart(catalog)
    cart.add_item('SKU1', 2)
    return cart


def test_successful_checkout_charges_payment_and_creates_order():
    cart = build_cart()
    inventory = Mock()
    inventory.getAvailable.return_value = 5
    payment_gateway = Mock()
    repo = FakeOrderRepository()
    engine = DiscountEngine([OrderDiscountRule()])

    service = CheckoutService(inventory, payment_gateway, repo, engine)
    result = service.checkout(cart, token='tok_success')

    assert result['success'] is True
    payment_gateway.charge.assert_called_once_with(1140.0, 'tok_success')
    assert len(repo.saved_orders) == 1
    assert repo.saved_orders[0].total == 1140.0


def test_payment_failure_returns_error_and_does_not_create_order():
    cart = build_cart()
    inventory = Mock()
    inventory.getAvailable.return_value = 5
    payment_gateway = Mock()
    payment_gateway.charge.side_effect = Exception('payment failed')
    repo = FakeOrderRepository()
    engine = DiscountEngine([OrderDiscountRule()])

    service = CheckoutService(inventory, payment_gateway, repo, engine)
    result = service.checkout(cart, token='tok_fail')

    assert result['success'] is False
    assert result['error'] == 'payment failed'
    assert len(repo.saved_orders) == 0
