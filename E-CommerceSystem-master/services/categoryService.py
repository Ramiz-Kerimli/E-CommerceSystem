
import uuid

from models.category import Category

from utils.validators import validate_id, validate_not_empty

from exceptions.customExceptions import (
    CategoryNotFoundError,
    DuplicateCategoryError
)


class CategoryService:

    def __init__(self, category_repository):
        self.category_repository = category_repository

    # Butun kateqoriyalari getirir
    def get_all_categories(self):
        return self.category_repository.get_all()

    # ID-ye gore kateqoriya tapir
    def get_category_by_id(self, category_id):
        validate_id(category_id)

        category = self.category_repository.get_by_id(category_id)

        if category is None:
            raise CategoryNotFoundError("Category not found.")

        return category

    # Yeni kateqoriya elave edir
    def add_category(self, name, description=""):
        validate_not_empty(name, "Category name")

        name = name.strip()

        if not isinstance(description, str):
            raise ValueError("Description must be text.")

        for category in self.category_repository.get_all():
            if category.get("name", "").strip().lower() == name.lower():
                raise DuplicateCategoryError(
                    "This category already exists."
                )

        category = Category(
            id=uuid.uuid4().hex,
            name=name,
            description=description.strip()
        )

        category_data = category.to_dict()

        self.category_repository.add(category_data)

        return category_data

    # Kateqoriyani yenileyir
    def update_category(self, category_id, name=None, description=None):
        old_category = self.get_category_by_id(category_id)

        updated_name = old_category["name"]
        updated_description = old_category.get("description", "")

        if name is not None:
            validate_not_empty(name, "Category name")
            updated_name = name.strip()

        if description is not None:
            if not isinstance(description, str):
                raise ValueError("Description must be text.")
            updated_description = description.strip()

        for category in self.category_repository.get_all():
            if (
                str(category.get("id")) != str(category_id)
                and category.get("name", "").strip().lower()
                == updated_name.lower()
            ):
                raise DuplicateCategoryError(
                    "This category already exists."
                )

        category = Category(
            id=old_category["id"],
            name=updated_name,
            description=updated_description,
            is_active=old_category.get("is_active", True)
        )

        updated_data = category.to_dict()

        result = self.category_repository.update(
            category_id,
            updated_data
        )

        if result is None:
            raise CategoryNotFoundError("Category not found.")

        return result

    # Kateqoriyani aktiv edir
    def activate_category(self, category_id):
        old_category = self.get_category_by_id(category_id)

        category = Category(
            id=old_category["id"],
            name=old_category["name"],
            description=old_category.get("description", ""),
            is_active=True
        )

        return self.category_repository.update(
            category_id,
            category.to_dict()
        )

    # Kateqoriyani deaktiv edir
    def deactivate_category(self, category_id):
        old_category = self.get_category_by_id(category_id)

        category = Category(
            id=old_category["id"],
            name=old_category["name"],
            description=old_category.get("description", ""),
            is_active=False
        )

        return self.category_repository.update(
            category_id,
            category.to_dict()
        )

    # Kateqoriyani silir
    def delete_category(self, category_id):
        validate_id(category_id)

        deleted_category = self.category_repository.delete(category_id)

        if deleted_category is None:
            raise CategoryNotFoundError("Category not found.")

        return deleted_category
