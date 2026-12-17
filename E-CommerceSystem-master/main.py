
from repositories.jsonRepo import JSONRepository
from services.authService import AuthService
from services.productService import ProductService
from services.userService import UserService
from services.cartService import CartService
from services.orderService import OrderService
from utils.helpers import initialize_database
from exceptions.customExceptions import ECommerceException


user_repository = JSONRepository("database/users.json")
product_repository = JSONRepository("database/products.json")
category_repository = JSONRepository("database/categories.json")
order_repository = JSONRepository("database/orders.json")
cart_repository = JSONRepository("database/carts.json")


auth_service = AuthService(user_repository)
product_service = ProductService(product_repository,category_repository)
user_service = UserService(user_repository)
cart_service = CartService(cart_repository,product_repository)
order_service = OrderService(order_repository,cart_repository,product_repository)

def show_products():
    products = product_service.get_all_products()

    print("\n========== PRODUCTS ==========")

    active_products = [
        product for product in products
        if product.get("is_active", True)
    ]

    if not active_products:
        print("No products available.")
        return

    for product in active_products:
        print(f"\nID: {product['id']}")
        print(f"Name: {product['name']}")
        print(f"Description: {product['description']}")
        print(f"Price: {product['price']}")
        print(f"Stock: {product['stock']}")
        print("------------------------------")


def show_customer_cart(customer_id):
    cart = cart_service.get_cart(customer_id)

    print("\n========== YOUR CART ==========")

    if not cart.get("items"):
        print("Your cart is empty.")
        return

    for item in cart["items"]:
        print(f"\nProduct: {item['product_name']}")
        print(f"Quantity: {item['quantity']}")
        print(f"Price: {item['unit_price']}")
        print(f"Subtotal: {item['subtotal']}")

    print("------------------------------")
    print(f"Total: {cart.get('total', 0)}")

def customer_menu(customer):
    while True:

        print("\n========== CUSTOMER MENU ==========")
        print("1. Browse Products - (Mehsullara bax)")
        print("2. Search Products - (Mehsul axtar)")
        print("3. Add Product to Cart - (Sebete mehsul elave et)")
        print("4. View Cart - (Sebete bax)")
        print("5. Remove Product from Cart - (Mehsulu sebetden sil)")
        print("6. Checkout - (Sifarisi tamamla)")
        print("7. My Orders - (Sifarislerim)")
        print("8. Logout - (Hesabdan cix)")

        choice = input("\nChoose an option: ").strip()

        try:

            if choice == "1":
                show_products()

            elif choice == "2":
                keyword = input("Enter product name: ").strip()

                results = product_service.search_products(keyword)

                print("\n========== SEARCH RESULTS ==========")

                if not results:
                    print("No products found.")

                for product in results:
                    if product.get("is_active", True):
                        print(
                            f"{product['name']} | "
                            f"Price: {product['price']} | "
                            f"Stock: {product['stock']}"
                        )

            elif choice == "3":
                product_id = input("Enter product ID: ").strip()
                quantity = int(input("Enter quantity: "))

                cart_service.add_to_cart(
                    customer.id,
                    product_id,
                    quantity
                )

                print("Product added to cart successfully.")

            elif choice == "4":
                show_customer_cart(customer.id)

            elif choice == "5":
                product_id = input("Enter product ID to remove: ").strip()

                cart_service.remove_from_cart(
                    customer.id,
                    product_id
                )

                print("Product removed from cart.")

            elif choice == "6":
                address = input("Enter shipping address: ").strip()

                order = order_service.checkout(
                    customer.id,
                    address
                )

                print("\nOrder created successfully!")
                print(f"Order ID: {order['id']}")
                print(f"Total: {order['total']}")

            elif choice == "7":
                orders = order_service.get_customer_orders(
                    customer.id
                )

                print("\n========== MY ORDERS ==========")

                if not orders:
                    print("You have no orders.")

                for order in orders:
                    print(f"\nOrder ID: {order['id']}")
                    print(f"Total: {order['total']}")
                    print(f"Status: {order['status']}")
                    print(f"Date: {order['created_at']}")

            elif choice == "8":
                print("You have logged out.")
                break
            else:
                print("Invalid choice. Please try again.")

        except ( ECommerceException, ValueError, TypeError, KeyError) as error:
            print(f"Error: {error}")


def admin_menu(admin):

    while True:

        print("\n========== ADMIN MENU ==========")
        print("1. View Products - (Mehsullara bax)")
        print("2. View Categories - (Kateqoriyalara bax)")
        print("3. View All Orders - (Butun sifarislere bax)")
        print("4. View Customers - (Musterilere bax)")
        print("5. Update Order Status - (Sifarisin statusunu deyis)")
        print("6. Logout - (Hesabdan cix)")


        choice = input("\nChoose an option: ").strip()

        try:
            if choice == "1":
                show_products()

            elif choice == "2":
                categories = category_repository.get_all()

                print("\n========== CATEGORIES ==========")

                for category in categories:
                    print(
                        f"{category['name']} "
                        f"| ID: {category['id']}"
                    )

            elif choice == "3":
                orders = order_service.get_all_orders()

                print("\n========== ALL ORDERS ==========")

                if not orders:
                    print("No orders found.")

                for order in orders:
                    print(f"\nOrder ID: {order['id']}")
                    print(f"Customer ID: {order['customer_id']}")
                    print(f"Total: {order['total']}")
                    print(f"Status: {order['status']}")

            elif choice == "4":
                customers = user_service.get_all_users()

                print("\n========== CUSTOMERS ==========")

                for user in customers:
                    if user.get("role", "").lower() == "customer":
                        print(
                            f"{user['name']} {user['surname']} "
                            f"| {user['email']}"
                        )

            elif choice == "5":
                order_id = input("Enter order ID: ").strip()
                new_status = input(
                    "Enter new status "
                    "(Confirmed, Processing, Shipped, Delivered, Cancelled): "
                ).strip()

                updated_order = order_service.update_order_status(
                    order_id,
                    new_status
                )

                print("Order status updated successfully.")

            elif choice == "6":
                print("Admin logged out.")
                break

            else:
                print("Invalid choice. Please try again.")

        except ( ECommerceException, ValueError, TypeError, KeyError) as error:
            print(f"Error: {error}")

def main():

    print("\n================================")
    print("       E-COMMERCE SYSTEM")
    print("================================")

    try:
        initialize_database(user_repository,category_repository,product_repository)

    except (ValueError, TypeError, OSError) as error:
        print(f"Database initialization error: {error}")
        return

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nChoose an option: ").strip()

        try:

            if choice == "1":
                print("\n========== CUSTOMER REGISTER ==========")

                name = input("Enter name: ").strip()
                surname = input("Enter surname: ").strip()
                email = input("Enter email: ").strip().lower()
                password = input("Enter password: ")
                confirm_password = input("Confirm password: ")

                auth_service.register(name,surname,email,password,confirm_password)

                print("\nRegistration successful!")

                # Automatically log in after registration
                customer = auth_service.login(email, password)

                print("\nWelcome to Customer Panel!")

                customer_menu(customer)

            elif choice == "2":
                print("\n========== LOGIN ==========")

                email = input("Enter email: ").strip().lower()
                password = input("Enter password: ")

                user = auth_service.login(email, password)

                print("\nLogin successful!")

                if user.role.lower() == "admin":
                    admin_menu(user)

                elif user.role.lower() == "customer":
                    customer_menu(user)

                else:
                    print("Unknown user role.")

            elif choice == "3":
                print("\nThank you for using E-Commerce System!")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ECommerceException,ValueError,TypeError,KeyError) as error:
            print(f"\nError: {error}")

        except OSError as error:
            print(f"\nFile error: {error}")


if __name__ == "__main__":
    main()
