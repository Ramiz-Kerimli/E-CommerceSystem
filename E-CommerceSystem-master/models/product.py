
from datetime import datetime


class Product:
    def __init__(
        self,
        id,
        name,
        description,
        price,
        stock,
        category_id,
        is_active=True,
        created_at=None,
        updated_at=None
    ):
        if not name or len(name.strip()) < 3:
            raise ValueError("Product name must be at least 3 characters.")

        if not description or not description.strip():
            raise ValueError("Product description cannot be empty.")

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
            raise ValueError("Product price must be greater than zero.")

        if not isinstance(stock, int) or isinstance(stock, bool) or stock < 0:
            raise ValueError("Product stock cannot be negative.")

        self.id = id
        self.name = name.strip()
        self.description = description.strip()
        self.__price = price
        self.__stock = stock
        self.category_id = category_id
        self.is_active = is_active

        now = datetime.now().isoformat(timespec="seconds")
        self.created_at = created_at or now
        self.updated_at = updated_at or now

    @property
    def price(self):
        return self.__price

    @property
    def stock(self):
        return self.__stock

    def update_price(self, new_price):
        if not isinstance(new_price, (int, float)) or isinstance(new_price, bool) or new_price <= 0:
            raise ValueError("Price must be greater than zero.")

        self.__price = new_price
        self.updated_at = datetime.now().isoformat(timespec="seconds")

    def update_stock(self, new_stock):
        if not isinstance(new_stock, int) or isinstance(new_stock, bool) or new_stock < 0:
            raise ValueError("Stock cannot be negative.")

        self.__stock = new_stock
        self.updated_at = datetime.now().isoformat(timespec="seconds")

    def reduce_stock(self, quantity):
        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if quantity > self.__stock:
            raise ValueError("Not enough stock.")

        self.__stock -= quantity
        self.updated_at = datetime.now().isoformat(timespec="seconds")

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.__price,
            "stock": self.__stock,
            "category_id": self.category_id,
            "is_active": self.is_active,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
