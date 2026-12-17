
import uuid
from datetime import datetime

from models.order import Order
from models.orderItem import OrderItem

from utils.validators import (
    validate_id,
    validate_shipping_address,
    validate_order_status
)

from exceptions.customExceptions import (
    OrderNotFoundError,
    ProductNotFoundError,
    EmptyCartError,
    InsufficientStockError,
    AuthorizationError
)


class OrderService:

    def __init__(
        self,
        order_repository,
        cart_repository,
        product_repository
    ):
        self.order_repository = order_repository
        self.cart_repository = cart_repository
        self.product_repository = product_repository

    # Sifaris yaratmaq
    def checkout(self, customer_id, shipping_address):
        validate_id(customer_id)
        validate_shipping_address(shipping_address)

        cart = self.cart_repository.get_by_id(customer_id)

        if cart is None or not cart.get("items"):
            raise EmptyCartError("Your cart is empty.")

        order_items = []
        products_to_update = []

        # Evvelce butun mehsullarin stokunu yoxlayiriq
        for cart_item in cart["items"]:
            product_id = cart_item["product_id"]

            product = self.product_repository.get_by_id(product_id)

            if product is None:
                raise ProductNotFoundError(
                    f"Product not found: {product_id}"
                )

            if not product.get("is_active", True):
                raise ValueError(
                    f"Product is inactive: {product['name']}"
                )

            quantity = cart_item["quantity"]

            if quantity > product["stock"]:
                raise InsufficientStockError(
                    f"Not enough stock for {product['name']}."
                )

            order_item = OrderItem(
                id=uuid.uuid4().hex,
                product_id=product["id"],
                product_name=product["name"],
                unit_price=product["price"],
                quantity=quantity
            )

            order_items.append(order_item)

            updated_product = product.copy()
            updated_product["stock"] -= quantity
            updated_product["updated_at"] = datetime.now().isoformat(
                timespec="seconds"
            )

            products_to_update.append(updated_product)

        # Sifaris obyekti yaradilir
        order = Order(
            id=uuid.uuid4().hex,
            customer_id=customer_id,
            items=order_items,
            shipping_address=shipping_address,
            status="Pending"
        )

        order_data = order.to_dict()

        # Stoklari yenileyirik
        for product in products_to_update:
            self.product_repository.update(
                product["id"],
                product
            )

        # Sifarisi JSON faylina yaziriq
        self.order_repository.add(order_data)

        # Sebeti bosaldiriq
        empty_cart = {
            "id": customer_id,
            "customer_id": customer_id,
            "items": [],
            "total": 0
        }

        self.cart_repository.update(customer_id, empty_cart)

        return order_data

    # Butun sifarisleri getirir (Admin ucun)
    def get_all_orders(self):
        return self.order_repository.get_all()

    # ID-ye gore sifaris tapir
    def get_order_by_id(self, order_id):
        validate_id(order_id)

        order = self.order_repository.get_by_id(order_id)

        if order is None:
            raise OrderNotFoundError("Order not found.")

        return order

    # Customer yalniz oz sifarislerini gore bilir
    def get_customer_orders(self, customer_id):
        validate_id(customer_id)

        orders = self.order_repository.get_all()

        return [
            order for order in orders
            if str(order.get("customer_id")) == str(customer_id)
        ]

    # Sifaris statusunu deyisir (Admin ucun)
    def update_order_status(self, order_id, new_status):
        order = self.get_order_by_id(order_id)

        validate_order_status(new_status)

        current_status = order["status"]

        transitions = {
            "Pending": ["Confirmed", "Cancelled"],
            "Confirmed": ["Processing", "Cancelled"],
            "Processing": ["Shipped"],
            "Shipped": ["Delivered"],
            "Delivered": [],
            "Cancelled": []
        }

        if new_status not in transitions.get(current_status, []):
            raise ValueError(
                f"Cannot change status from {current_status} "
                f"to {new_status}."
            )

        if new_status == "Cancelled":
            return self.cancel_order(order_id)

        updated_order = order.copy()
        updated_order["status"] = new_status

        return self.order_repository.update(
            order_id,
            updated_order
        )

    # Sifarisi legv edir ve stoku geri qaytarir
    def cancel_order(self, order_id, customer_id=None):
        order = self.get_order_by_id(order_id)

        if customer_id is not None:
            validate_id(customer_id)

            if str(order["customer_id"]) != str(customer_id):
                raise AuthorizationError(
                    "You cannot cancel another customer's order."
                )

        if order["status"] == "Cancelled":
            raise ValueError("This order is already cancelled.")

        if order["status"] not in ["Pending", "Confirmed"]:
            raise ValueError(
                "Only Pending or Confirmed orders can be cancelled."
            )

        # Evvelce butun mehsullarin movcudlugunu yoxlayiriq
        products_to_update = []

        for item in order["items"]:
            product = self.product_repository.get_by_id(
                item["product_id"]
            )

            if product is None:
                raise ProductNotFoundError(
                    "A product from this order no longer exists."
                )

            updated_product = product.copy()
            updated_product["stock"] += item["quantity"]
            updated_product["updated_at"] = datetime.now().isoformat(
                timespec="seconds"
            )

            products_to_update.append(updated_product)

        # Stoklari geri artiririq
        for product in products_to_update:
            self.product_repository.update(
                product["id"],
                product
            )

        # Sifarisin statusunu legv edirik
        updated_order = order.copy()
        updated_order["status"] = "Cancelled"

        return self.order_repository.update(
            order_id,
            updated_order
        )
