from datetime import datetime, timezone
from src.order import Order


class CheckoutService:
    def __init__(self, inventory, payment_gateway, order_repository, discount_engine):
        self.inventory = inventory
        self.payment_gateway = payment_gateway
        self.order_repository = order_repository
        self.discount_engine = discount_engine

    def checkout(self, cart, token: str):
        if not cart.get_items():
            return {'success': False, 'error': 'cart is empty'}

        for item in cart.get_items():
            available = self.inventory.getAvailable(item.sku)
            if item.quantity > available:
                return {'success': False, 'error': f'insufficient inventory for {item.sku}'}

        final_total = self.discount_engine.final_total(cart)

        try:
            self.payment_gateway.charge(final_total, token)
        except Exception as exc:
            return {'success': False, 'error': str(exc)}

        order = Order(
            line_items=cart.get_items(),
            total=final_total,
            timestamp=datetime.now(timezone.utc),
        )
        self.order_repository.save(order)
        return {'success': True, 'order': order, 'total': final_total}
