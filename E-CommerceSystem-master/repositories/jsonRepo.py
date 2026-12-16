
import json
import os


class JSONRepository:
    def __init__(self, file_path):
        self.file_path = file_path

        folder = os.path.dirname(file_path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        if not os.path.exists(self.file_path):
            self.write_all([])

    def read_all(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("JSON file must contain a list.")

            return data

        except json.JSONDecodeError:
            raise ValueError(
                f"Invalid JSON format in {self.file_path}"
            )

    def write_all(self, data):
        if not isinstance(data, list):
            raise ValueError("Data must be a list.")

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    def get_all(self):
        return self.read_all()

    def get_by_id(self, item_id):
        for item in self.read_all():
            if str(item.get("id")) == str(item_id):
                return item

        return None

    def add(self, item):
        if not isinstance(item, dict):
            raise ValueError("Item must be a dictionary.")

        data = self.read_all()

        if self.get_by_id(item.get("id")) is not None:
            raise ValueError("An item with this ID already exists.")

        data.append(item)
        self.write_all(data)
        return item

    def update(self, item_id, updated_data):
        if not isinstance(updated_data, dict):
            raise ValueError("Updated data must be a dictionary.")

        data = self.read_all()

        for index, item in enumerate(data):
            if str(item.get("id")) == str(item_id):
                updated_data["id"] = item.get("id")
                data[index] = updated_data
                self.write_all(data)
                return updated_data

        return None

    def delete(self, item_id):
        data = self.read_all()

        for index, item in enumerate(data):
            if str(item.get("id")) == str(item_id):
                deleted_item = data.pop(index)
                self.write_all(data)
                return deleted_item

        return None
