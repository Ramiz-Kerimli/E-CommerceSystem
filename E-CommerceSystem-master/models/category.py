
class Category:
    def __init__(self, id, name, description, is_active=True):
        if not name or not name.strip():
            raise ValueError("Category name cannot be empty.")

        self.id = id
        self.name = name.strip()
        self.description = description
        self.is_active = is_active

    def update_details(self, name=None, description=None):
        if name is not None:
            if not name.strip():
                raise ValueError("Category name cannot be empty.")
            self.name = name.strip()

        if description is not None:
            self.description = description

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "is_active": self.is_active
        }
