
from models.user import User


class Customer(User):

    def __init__(
        self, id, name, surname, email, password, role, createdAt, cart=None
    ):
        super().__init__(
            id, name, surname, email, password, role, createdAt
        )
        self.cart = cart

    def view_products(self, product_service):
        return product_service.get_all_products()

    def search_products(self, product_service, keyword):
        return product_service.search_products(keyword)

    def add_to_cart(self, cart_service, product_id, quantity):
        return cart_service.add_to_cart(
            self.id, product_id, quantity
        )

    def remove_from_cart(self, cart_service, product_id):
        return cart_service.remove_from_cart(
            self.id, product_id
        )

    def checkout(self, order_service, shipping_address):
        return order_service.checkout(
            self.id, shipping_address
        )

    def view_orders(self, order_service):
        return order_service.get_customer_orders(self.id)

    def get_dashboard(self):
        return {
            "role": "Customer",
            "message": f"Welcome to Customer Dashboard, {self.name}!"
        }
