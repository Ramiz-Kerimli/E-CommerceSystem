
import re


# USER VALIDATORS

def validate_name(name):
    if not isinstance(name, str) or len(name.strip()) < 2:
        raise ValueError("Name must contain at least 2 characters.")
    return True


def validate_email(email):
    if not isinstance(email, str):
        raise ValueError("Email must be text.")

    pattern = r"^[\w.-]+@[\w.-]+\.\w+$"

    if not re.match(pattern, email):
        raise ValueError("Enter a valid email address.")

    return True


def validate_password(password):
    if not isinstance(password, str) or len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    if not re.search(r"[A-Z]", password):
        raise ValueError("Password needs an uppercase letter.")

    if not re.search(r"[a-z]", password):
        raise ValueError("Password needs a lowercase letter.")

    if not re.search(r"\d", password):
        raise ValueError("Password needs a number.")

    return True


def validate_confirm_password(password, confirm_password):
    if password != confirm_password:
        raise ValueError("Passwords do not match.")

    return True


# PRODUCT VALIDATORS

def validate_product_name(name):
    if not isinstance(name, str) or len(name.strip()) < 3:
        raise ValueError("Product name must contain at least 3 characters.")

    return True


def validate_description(description):
    if not isinstance(description, str):
        raise ValueError("Description must be text.")

    if len(description.strip()) < 5:
        raise ValueError("Description must contain at least 5 characters.")

    return True


def validate_price(price):
    if isinstance(price, bool) or not isinstance(price, (int, float)):
        raise ValueError("Price must be a number.")

    if price <= 0:
        raise ValueError("Price must be greater than zero.")

    return True


def validate_stock(stock):
    if isinstance(stock, bool) or not isinstance(stock, int):
        raise ValueError("Stock must be an integer.")

    if stock < 0:
        raise ValueError("Stock cannot be negative.")

    return True


# CART VALIDATORS

def validate_quantity(quantity):
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise ValueError("Quantity must be an integer.")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return True


def validate_stock_availability(quantity, stock):
    validate_quantity(quantity)
    validate_stock(stock)

    if quantity > stock:
        raise ValueError("Not enough product stock.")

    return True


# ORDER VALIDATORS

def validate_order_status(status):
    allowed_statuses = [
        "Pending",
        "Processing",
        "Shipped",
        "Delivered",
        "Cancelled"
    ]

    if status not in allowed_statuses:
        raise ValueError("Invalid order status.")

    return True


def validate_shipping_address(address):
    if not isinstance(address, str) or not address.strip():
        raise ValueError("Shipping address cannot be empty.")

    if len(address.strip()) < 5:
        raise ValueError("Shipping address is too short.")

    return True


# GENERAL VALIDATORS

def validate_id(item_id):
    if item_id is None:
        raise ValueError("ID cannot be empty.")

    if isinstance(item_id, bool):
        raise ValueError("Invalid ID.")

    if isinstance(item_id, str) and not item_id.strip():
        raise ValueError("ID cannot be empty.")

    return True


def validate_positive_number(number):
    if isinstance(number, bool) or not isinstance(number, (int, float)):
        raise ValueError("Value must be a number.")

    if number <= 0:
        raise ValueError("Value must be greater than zero.")

    return True


def validate_not_empty(value, field_name="Value"):
    if value is None:
        raise ValueError(f"{field_name} cannot be empty.")

    if isinstance(value, str) and not value.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return True
