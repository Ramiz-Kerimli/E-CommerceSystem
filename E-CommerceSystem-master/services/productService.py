
import uuid

from models.product import Product

from utils.validators import (
    validate_product_name,
    validate_price,
    validate_stock,
    validate_description,
    validate_id
)

from exceptions.customExceptions import (
    ProductNotFoundError,
    CategoryNotFoundError
)


class ProductService:

    def __init__(self, product_repository, category_repository):
        self.product_repository = product_repository
        self.category_repository = category_repository

    # Butun mehsullari getirir
    def get_all_products(self):
        return self.product_repository.get_all()

    # ID-ye gore mehsul tapir
    def get_product_by_id(self, product_id):
        validate_id(product_id)

        product = self.product_repository.get_by_id(product_id)

        if product is None:
            raise ProductNotFoundError("Product not found.")

        return product

    # Yeni mehsul elave edir
    def add_product(self, product_data):
        if not isinstance(product_data, dict):
            raise ValueError("Product data must be a dictionary.")

        name = product_data.get("name")
        description = product_data.get("description")
        price = product_data.get("price")
        stock = product_data.get("stock")
        category_id = product_data.get("category_id")

        validate_product_name(name)
        validate_description(description)
        validate_price(price)
        validate_stock(stock)
        validate_id(category_id)

        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise CategoryNotFoundError("Category not found.")

        if not category.get("is_active", True):
            raise ValueError("This category is inactive.")

        product = Product(
            id=uuid.uuid4().hex,
            name=name,
            description=description,
            price=price,
            stock=stock,
            category_id=category_id
        )

        saved_product = product.to_dict()

        self.product_repository.add(saved_product)

        return saved_product

    # Mehsul melumatlarini yenileyir
    def update_product(self, product_id, product_data):
        if not isinstance(product_data, dict):
            raise ValueError("Product data must be a dictionary.")

        old_product = self.get_product_by_id(product_id)

        updated_data = old_product.copy()

        allowed_fields = [
            "name",
            "description",
            "price",
            "stock",
            "category_id",
            "is_active"
        ]

        for field in allowed_fields:
            if field in product_data:
                updated_data[field] = product_data[field]

        validate_product_name(updated_data["name"])
        validate_description(updated_data["description"])
        validate_price(updated_data["price"])
        validate_stock(updated_data["stock"])
        validate_id(updated_data["category_id"])

        category = self.category_repository.get_by_id(
            updated_data["category_id"]
        )

        if category is None:
            raise CategoryNotFoundError("Category not found.")

        if not category.get("is_active", True):
            raise ValueError("This category is inactive.")

        product = Product(
            id=old_product["id"],
            name=updated_data["name"],
            description=updated_data["description"],
            price=updated_data["price"],
            stock=updated_data["stock"],
            category_id=updated_data["category_id"],
            is_active=updated_data.get("is_active", True),
            created_at=old_product.get("created_at")
        )

        saved_product = product.to_dict()

        result = self.product_repository.update(
            product_id,
            saved_product
        )

        if result is None:
            raise ProductNotFoundError("Product not found.")

        return result

    # Mehsulu silir
    def delete_product(self, product_id):
        validate_id(product_id)

        deleted_product = self.product_repository.delete(product_id)

        if deleted_product is None:
            raise ProductNotFoundError("Product not found.")

        return deleted_product

    # Mehsullari ada gore axtarir
    def search_products(self, keyword):
        if not isinstance(keyword, str):
            raise ValueError("Search keyword must be text.")

        keyword = keyword.strip().lower()

        if not keyword:
            raise ValueError("Search keyword cannot be empty.")

        products = self.product_repository.get_all()

        results = []

        for product in products:
            if keyword in product.get("name", "").lower():
                results.append(product)

        return results
