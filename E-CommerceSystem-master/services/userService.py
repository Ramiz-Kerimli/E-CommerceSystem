
from utils.validators import (
    validate_id,
    validate_name,
    validate_email
)

from exceptions.customExceptions import (
    UserNotFoundError,
    DuplicateEmailError
)


class UserService:

    def __init__(self, user_repository):
        self.user_repository = user_repository

    # Butun istifadecileri getirir
    def get_all_users(self):
        users = self.user_repository.get_all()

        # Parol hash-lerini siyahida gostermirik
        safe_users = []

        for user in users:
            safe_user = user.copy()
            safe_user.pop("password", None)
            safe_users.append(safe_user)

        return safe_users

    # ID-ye gore istifadeci tapir
    def get_user_by_id(self, user_id):
        validate_id(user_id)

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError("User not found.")

        safe_user = user.copy()
        safe_user.pop("password", None)

        return safe_user

    # Istifadeci melumatlarini yenileyir
    def update_user(self, user_id, user_data):
        validate_id(user_id)

        if not isinstance(user_data, dict):
            raise ValueError("User data must be a dictionary.")

        old_user = self.user_repository.get_by_id(user_id)

        if old_user is None:
            raise UserNotFoundError("User not found.")

        updated_data = old_user.copy()

        allowed_fields = ["name", "surname", "email"]

        for field in allowed_fields:
            if field in user_data:
                updated_data[field] = user_data[field]

        validate_name(updated_data["name"])
        validate_name(updated_data["surname"])
        validate_email(updated_data["email"])

        updated_email = updated_data["email"].strip().lower()

        for user in self.user_repository.get_all():
            if (
                str(user.get("id")) != str(user_id)
                and user.get("email", "").strip().lower()
                == updated_email
            ):
                raise DuplicateEmailError(
                    "This email is already registered."
                )

        updated_data["email"] = updated_email

        result = self.user_repository.update(
            user_id,
            updated_data
        )

        if result is None:
            raise UserNotFoundError("User not found.")

        safe_result = result.copy()
        safe_result.pop("password", None)

        return safe_result

    # Istifadecini bloklayir
    def block_user(self, user_id):
        validate_id(user_id)

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError("User not found.")

        updated_data = user.copy()
        updated_data["is_blocked"] = True

        return self.user_repository.update(
            user_id,
            updated_data
        )

    # Istifadecinin blokunu goturur
    def unblock_user(self, user_id):
        validate_id(user_id)

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError("User not found.")

        updated_data = user.copy()
        updated_data["is_blocked"] = False

        return self.user_repository.update(
            user_id,
            updated_data
        )

    # Istifadecini silir
    def delete_user(self, user_id):
        validate_id(user_id)

        user = self.user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError("User not found.")

        deleted_user = self.user_repository.delete(user_id)

        if deleted_user is None:
            raise UserNotFoundError("User not found.")

        safe_user = deleted_user.copy()
        safe_user.pop("password", None)

        return safe_user
