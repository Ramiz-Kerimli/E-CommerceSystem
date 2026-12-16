class User:
    def __init__(self, id, name, surname, email, password, role, createdAt):
        self.id = id
        self.name = name
        self.surname = surname
        self.email = email
        self.__password = password
        self.role = role
        self.created_at = createdAt

    def get_full_name(self):
        return f"{self.name} {self.surname}"

    def change_password(self, new_password_hash):
        if not new_password_hash:
            raise ValueError("Password hash cannot be empty.")

        self.__password = new_password_hash

    def get_profile(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "email": self.email,
            "role": self.role,
            "created_at": self.created_at
        }

    def get_password_hash(self):
        return self.__password