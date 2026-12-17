
from types import SimpleNamespace
from models.cart import Cart, CartItem
from utils.validators import (validate_id,validate_quantity,validate_stock_availability)
from exceptions.customExceptions import (ProductNotFoundError,InsufficientStockError)

class CartService:

    def __init__(self, cart_repository, product_repository):
        self.cart_repository = cart_repository
        self.product_repository = product_repository

    # Saxlanmis sebeti Cart obyektine cevirir
    def _build_cart(self, customer_id, cart_data=None):
        cart = Cart(customer_id)

        if cart_data is None:
            return cart

        for item_data in cart_data.get("items", []):
            product = SimpleNamespace(
                id=item_data["product_id"],
                name=item_data["product_name"],
                price=item_data["unit_price"],
                stock=item_data["quantity"]
            )

            cart.items.append(
                CartItem(product, item_data["quantity"])  
            )

        return cart

    # Sebeti JSON faylinda saxlayir
    def _save_cart(self, cart):
        cart_data = cart.to_dict()

        # Repository ID ile isleyir
        cart_data["id"] = cart.customer_id

        existing_cart = self.cart_repository.get_by_id(
            cart.customer_id
        )

        if existing_cart is None:
            self.cart_repository.add(cart_data)
        else:
            self.cart_repository.update(
                cart.customer_id,
                cart_data
            )

        return cart_data

    # Musterinin sebetini getirir
    def get_cart(self, customer_id):
        validate_id(customer_id)

        cart_data = self.cart_repository.get_by_id(customer_id)

        if cart_data is None:
            cart = Cart(customer_id)
            return self._save_cart(cart)

        return cart_data

    # Sebete mehsul elave edir
    def add_to_cart(self, customer_id, product_id, quantity):
        validate_id(customer_id)
        validate_id(product_id)
        validate_quantity(quantity)

        product_data = self.product_repository.get_by_id(
            product_id
        )

        if product_data is None:
            raise ProductNotFoundError("Product not found.")

        if not product_data.get("is_active", True):
            raise ValueError("This product is inactive.")

        validate_stock_availability(
            quantity,
            product_data["stock"]
        )

        cart_data = self.cart_repository.get_by_id(customer_id)

        cart = self._build_cart(customer_id, cart_data)

        product = SimpleNamespace(
            id=product_data["id"],
            name=product_data["name"],
            price=product_data["price"],
            stock=product_data["stock"]
        )

        try:
            cart.add_item(product, quantity)
        except ValueError as error:
            raise InsufficientStockError(str(error)) from error

        return self._save_cart(cart)

    # Sebetden mehsul silir
    def remove_from_cart(self, customer_id, product_id):
        validate_id(customer_id)
        validate_id(product_id)

        cart_data = self.cart_repository.get_by_id(customer_id)

        if cart_data is None:
            raise ValueError("Cart is empty.")

        cart = self._build_cart(customer_id, cart_data)

        removed = cart.remove_item(product_id)

        if not removed:
            raise ProductNotFoundError(
                "Product not found in cart."
            )

        return self._save_cart(cart)

    # Sebeti tam temizleyir
    def clear_cart(self, customer_id):
        validate_id(customer_id)

        cart_data = self.cart_repository.get_by_id(customer_id)

        if cart_data is None:
            return Cart(customer_id).to_dict()

        cart = self._build_cart(customer_id, cart_data)
        cart.clear()

        return self._save_cart(cart)
