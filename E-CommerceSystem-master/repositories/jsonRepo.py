import json
import os

class JSONRepository:

    def __init__(self, file_path):
        self.file_path = file_path

        folder = os.path.dirname(file_path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        if not os.path.exists(self.file_path):
            self.write([])

    #JSON faylindan melumatlari oxuyur
    def read(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                content = file.read()

                if not content.strip():
                    return []

                data = json.loads(content)

                if not isinstance(data, list):
                    raise ValueError("JSON file must contain a list.")

                return data

        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON format: {self.file_path}"
            ) from error

        except FileNotFoundError:
            self.write([])
            return []

    #Melumatlari JSON faylina yazir
    def write(self, data):
        if not isinstance(data, list):
            raise ValueError("Data must be a list.")

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data,file,ensure_ascii=False,indent=4)

    #  ID-ye gore melumat tapir
    def get_by_id(self, item_id):
        for item in self.read():
            if str(item.get("id")) == str(item_id):
                return item

        return None

    # Butun melumatlari getirir
    def get_all(self):
        return self.read()

    #  Yeni melumat elave edir
    def add(self, item):
        if not isinstance(item, dict):
            raise ValueError("Item must be a dictionary.")

        data = self.read()

        for existing_item in data:
            if str(existing_item.get("id")) == str(item.get("id")):
                raise ValueError("This ID already exists.")

        data.append(item)
        self.write(data)

        return item

    #  Movcud melumati yenileyir
    def update(self, item_id, updated_data):
        if not isinstance(updated_data, dict):
            raise ValueError("Updated data must be a dictionary.")

        data = self.read()

        for index, item in enumerate(data):
            if str(item.get("id")) == str(item_id):
                new_data = updated_data.copy()
                new_data["id"] = item["id"]

                data[index] = new_data
                self.write(data)

                return new_data

        return None

    # ID-ye gore melumati silir
    def delete(self, item_id):
        data = self.read()

        for index, item in enumerate(data):
            if str(item.get("id")) == str(item_id):
                deleted_item = data.pop(index)
                self.write(data)

                return deleted_item

        return None
