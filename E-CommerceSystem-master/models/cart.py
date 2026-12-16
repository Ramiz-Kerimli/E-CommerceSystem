
class CartItem:
    def __init__(self, product, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if quantity > product.stock:
            raise ValueError("Not enough product stock.")

        self.product_id = product.id
        self.product_name = product.name
        self.unit_price = product.price
        self.quantity = quantity

    @property
    def subtotal(self):
        return self.unit_price * self.quantity

    def update_quantity(self, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        self.quantity = quantity

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "product_name": self.product_name,
            "unit_price": self.unit_price,
            "quantity": self.quantity,
            "subtotal": self.subtotal
        }


class Cart:
    def __init__(self, customer_id, items=None):
        self.customer_id = customer_id
        self.items = items if items is not None else []

    def add_item(self, product, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if quantity > product.stock:
            raise ValueError("Not enough product stock.")

        for item in self.items:
            if item.product_id == product.id:
                new_quantity = item.quantity + quantity

                if new_quantity > product.stock:
                    raise ValueError("Not enough product stock.")

                item.update_quantity(new_quantity)
                return item

        new_item = CartItem(product, quantity)
        self.items.append(new_item)
        return new_item

    def remove_item(self, product_id):
        for item in self.items:
            if item.product_id == product_id:
                self.items.remove(item)
                return True

        return False

    def clear(self):
        self.items.clear()

    def get_total(self):
        return sum(item.subtotal for item in self.items)

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "items": [item.to_dict() for item in self.items],
            "total": self.get_total()
        }
