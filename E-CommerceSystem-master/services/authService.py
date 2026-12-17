
import uuid
import hashlib
import secrets
from datetime import datetime
from models.admin import Admin
from models.customer import Customer
from utils.validators import (validate_name,validate_email,validate_password,validate_confirm_password)
from exceptions.customExceptions import (DuplicateEmailError,InvalidCredentialsError)

class AuthService:

    def __init__(self, user_repository):
        self.user_repository = user_repository

    def _hash_password(self, password, salt=None):
        if salt is None:
            salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            200000 ).hex() # sifrenin qirilmasni cethinlrsdirir

        return f"{salt}${password_hash}" # password-u salt ile hash edir ve geri qaytarir

    def _verify_password(self, password, stored_password):
        try:
            salt, saved_hash = stored_password.split("$", 1)

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt.encode("utf-8"),
                200000
            ).hex()

            return secrets.compare_digest(new_hash, saved_hash)

        except (ValueError, AttributeError):
            return False

    def register(self,name,surname,email,password,confirm_password):
        validate_name(name)
        validate_name(surname)
        validate_email(email)
        validate_password(password)
        validate_confirm_password(password, confirm_password)

        email = email.strip().lower()

        users = self.user_repository.get_all()

        for user in users:
            if user.get("email", "").strip().lower() == email: #emailin tekrarlanmasini yoxlayir
                raise DuplicateEmailError(
                    "This email is already registered."
                )

        user_data = {
            "id": uuid.uuid4().hex,
            "name": name.strip(),
            "surname": surname.strip(),
            "email": email,
            "password": self._hash_password(password),# 
            "role": "customer",
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            ),
            "is_blocked": False
        }

        self.user_repository.add(user_data)

        return Customer(
            user_data["id"],
            user_data["name"],
            user_data["surname"],
            user_data["email"],
            user_data["password"],
            user_data["role"],
            user_data["created_at"]
        )

    def login(self, email, password):
        if not isinstance(email, str) or not isinstance(password, str): # email ve password-un duzgun olmagini yoxlayir 
            raise InvalidCredentialsError("Invalid email or password.")

        email = email.strip().lower()

        users = self.user_repository.get_all()

        for user in users:
            if user.get("email", "").strip().lower() == email:

                if user.get("is_blocked", False):
                    raise InvalidCredentialsError(
                        "This account is blocked."
                    )

                if not self._verify_password(password,user.get("password", "")):
                    raise InvalidCredentialsError("Invalid email or password.")

                role = user.get("role", "").lower()

                if role == "admin":
                    return Admin(
                        user["id"],
                        user["name"],
                        user["surname"],
                        user["email"],
                        user["password"],
                        user["role"],
                        user.get("created_at", user.get("createdAt"))
                    )

                if role == "customer":
                    return Customer(
                        user["id"],
                        user["name"],
                        user["surname"],
                        user["email"],
                        user["password"],
                        user["role"],
                        user.get("created_at", user.get("createdAt"))
                    )

                raise InvalidCredentialsError(
                    "Unknown account role."
                )

        raise InvalidCredentialsError(
            "Invalid email or password."
        )
