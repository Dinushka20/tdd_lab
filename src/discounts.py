class BulkDiscountRule:
    def discount(self, cart) -> float:
        total_discount = 0.0
        for item in cart.get_items():
            if item.quantity >= 10:
                total_discount += item.line_total() * 0.10
        return total_discount


class OrderDiscountRule:
    def discount(self, cart, running_subtotal: float) -> float:
        if running_subtotal >= 1000:
            return running_subtotal * 0.05
        return 0.0


class DiscountEngine:
    def __init__(self, rules=None):
        self.rules = rules or []

    def total_discount(self, cart) -> float:
        bulk_discount = 0.0
        order_discount = 0.0

        for rule in self.rules:
            if isinstance(rule, BulkDiscountRule):
                bulk_discount += rule.discount(cart)

        running_subtotal = cart.subtotal() - bulk_discount

        for rule in self.rules:
            if isinstance(rule, OrderDiscountRule):
                order_discount += rule.discount(cart, running_subtotal)

        return bulk_discount + order_discount

    def final_total(self, cart) -> float:
        return cart.subtotal() - self.total_discount(cart)
