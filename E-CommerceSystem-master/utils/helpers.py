
import uuid
import hashlib
import secrets
from datetime import datetime
from getpass import getpass

from utils.validators import (
    validate_name,
    validate_email,
    validate_password
)


def generate_id():
    """Her obyekt ucun unikal ID yaradir."""
    return uuid.uuid4().hex


def hash_password(password):
    """Password-u salt ile hash edir."""
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200000
    ).hex()

    return f"{salt}${password_hash}"


def seed_categories(category_repository):
    """Ilk ise salinmada 5 kateqoriya yaradir."""

    if category_repository.get_all():
        return

    categories = [
        ("Electronics", "Electronic devices and gadgets"),
        ("Clothing", "Clothes and fashion"),
        ("Books", "Books and educational materials"),
        ("Home & Kitchen", "Home and kitchen products"),
        ("Accessories", "Various accessories")
    ]

    for name, description in categories:
        category_repository.add({
            "id": generate_id(),
            "name": name,
            "description": description,
            "is_active": True
        })


def seed_products(product_repository, category_repository):
    """Ilk ise salinmada 15 mehsul yaradir."""

    if product_repository.get_all():
        return

    categories = category_repository.get_all()

    if len(categories) < 5:
        raise ValueError("Five categories are required.")

    products = [
        ("Laptop", "Powerful laptop for everyday work", 1500, 10, 0),
        ("Smartphone", "Modern smartphone", 900, 15, 0),
        ("Headphones", "Wireless headphones", 120, 25, 0),

        ("T-Shirt", "Comfortable cotton T-shirt", 25, 40, 1),
        ("Jeans", "Classic blue jeans", 60, 20, 1),
        ("Jacket", "Warm everyday jacket", 110, 12, 1),

        ("Python Basics", "Introduction to Python programming", 30, 35, 2),
        ("OOP Guide", "Object oriented programming guide", 40, 20, 2),
        ("Science Book", "Educational science book", 22, 18, 2),

        ("Coffee Maker", "Home coffee maker", 85, 10, 3),
        ("Blender", "Kitchen blender", 65, 14, 3),
        ("Desk Lamp", "LED desk lamp", 28, 30, 3),

        ("Watch", "Classic wrist watch", 75, 16, 4),
        ("Backpack", "Everyday travel backpack", 50, 22, 4),
        ("Sunglasses", "Modern sunglasses", 35, 28, 4)
    ]

    for name, description, price, stock, category_index in products:
        product_repository.add({
            "id": generate_id(),
            "name": name,
            "description": description,
            "price": price,
            "stock": stock,
            "category_id": categories[category_index]["id"],
            "is_active": True,
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "updated_at": datetime.now().isoformat(timespec="seconds")
        })


def create_initial_admin(user_repository):
    """Ilk ise salinmada Admin hesabini yaradir."""

    users = user_repository.get_all()

    if any(user.get("role") == "admin" for user in users):
        return

    print("\nINITIAL ADMIN SETUP")
    print("-------------------")

    while True:
        name = input("Admin name: ").strip()
        surname = input("Admin surname: ").strip()
        email = input("Admin email: ").strip().lower()
        password = getpass("Admin password: ")
        confirm_password = getpass("Confirm password: ")

        try:
            validate_name(name)
            validate_name(surname)
            validate_email(email)
            validate_password(password)

            if password != confirm_password:
                raise ValueError("Passwords do not match.")

            if any(
                user.get("email", "").lower() == email
                for user in users
            ):
                raise ValueError("This email is already registered.")

            admin_data = {
                "id": generate_id(),
                "name": name,
                "surname": surname,
                "email": email,
                "password": hash_password(password),
                "role": "admin",
                "created_at": datetime.now().isoformat(
                    timespec="seconds"
                ),
                "is_blocked": False
            }

            user_repository.add(admin_data)

            print("Initial Admin account created successfully.")
            break

        except (ValueError, TypeError) as error:
            print(f"Error: {error}")
            print("Please enter the information again.\n")


def initialize_database(
    user_repository,
    category_repository,
    product_repository
):
    """Ilkin database melumatlarini hazirlayir."""

    seed_categories(category_repository)

    seed_products(
        product_repository,
        category_repository
    )

    create_initial_admin(user_repository)
