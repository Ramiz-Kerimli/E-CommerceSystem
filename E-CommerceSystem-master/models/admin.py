from models.user import User


class Admin(User):

    def __init__(self, id, name, surname, email, password, role, createdAt):
        super().__init__(
            id, name, surname, email, password, role, createdAt
        )

    def add_product(self, product_service, product_data):
        return product_service.add_product(product_data)

    def update_product(self, product_service, product_id, product_data):
        return product_service.update_product(product_id, product_data)

    def delete_product(self, product_service, product_id):
        return product_service.delete_product(product_id)

    def manage_orders(self, order_service):
        return order_service.get_all_orders()

    def manage_users(self, user_service):
        return user_service.get_all_users()

    def get_dashboard(self):
        return {
            "role": "Admin",
            "message": f"Welcome to Admin Dashboard, {self.name}!"
        }