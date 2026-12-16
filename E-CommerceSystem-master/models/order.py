
from datetime import datetime


class Order:
    def __init__(
        self,
        id,
        customer_id,
        items,
        shipping_address,
        status="Pending",
        created_at=None
    ):
        if not items:
            raise ValueError("Order must contain at least one item.")

        if not shipping_address or not shipping_address.strip():
            raise ValueError("Shipping address cannot be empty.")

        self.id = id
        self.customer_id = customer_id
        self.items = items
        self.shipping_address = shipping_address.strip()
        self.status = status
        self.created_at = created_at or datetime.now().isoformat(
            timespec="seconds"
        )

        self.__total = sum(item.total for item in self.items)

    @property
    def total(self):
        return self.__total

    def update_status(self, new_status):
        allowed_statuses = [
            "Pending",
            "Processing",
            "Shipped",
            "Delivered",
            "Cancelled"
        ]

        if new_status not in allowed_statuses:
            raise ValueError("Invalid order status.")

        self.status = new_status

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "items": [item.to_dict() for item in self.items],
            "shipping_address": self.shipping_address,
            "total": self.__total,
            "status": self.status,
            "created_at": self.created_at
        }
