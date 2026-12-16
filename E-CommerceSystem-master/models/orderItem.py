
class OrderItem:
    def __init__(
        self,
        id,
        product_id,
        product_name,
        unit_price,
        quantity
    ):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if not isinstance(unit_price, (int, float)) or isinstance(unit_price, bool) or unit_price <= 0:
            raise ValueError("Unit price must be greater than zero.")

        self.id = id
        self.product_id = product_id
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.__total = unit_price * quantity

    @property
    def total(self):
        return self.__total

    def to_dict(self):
        return {
            "id": self.id,
            "product_id": self.product_id,
            "product_name": self.product_name,
            "unit_price": self.unit_price,
            "quantity": self.quantity,
            "total": self.__total
        }
