import json
import os


class JsonFileHandler:
    def __init__(self, directory, filename):
        self.directory = directory
        self.filename = filename
        self.file_path = os.path.join(directory, filename)

        # Create the directory if it doesn't exist
        os.makedirs(self.directory, exist_ok=True)

    def exists(self):
        return os.path.exists(self.file_path)

    def create(self, default_data=None):
        if default_data is None:
            default_data = []

        if not self.exists():
            self.write(default_data)

    def read(self):
        self.create()

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

                if isinstance(data, str):
                    try:
                        return json.loads(data)
                    except json.JSONDecodeError:
                        return []

                return data

        except json.JSONDecodeError:
            return []

    def write(self, data):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def append(self, item):
        data = self.read()
        if not isinstance(data, list):
            data = []
        data.append(item)
        self.write(data)

    def extend(self, items):
        data = self.read()
        if not isinstance(data, list):
            data = []
        data.extend(items)
        self.write(data)

    def clear(self):
        self.write([])

    def delete_file(self):
        if self.exists():
            os.remove(self.file_path)

    def count(self):
        return len(self.read())

    def is_empty(self):
        return self.count() == 0

    def find(self, key, value):
        for item in self.read():
            if item.get(key) == value:
                return item
        return None

    def filter(self, key, value):
        return [
            item
            for item in self.read()
            if item.get(key) == value
        ]

    def update(self, key, value, new_data):
        data = self.read()

        for index, item in enumerate(data):
            if item.get(key) == value:
                data[index].update(new_data)
                self.write(data)
                return True

        return False

    def delete(self, key, value):
        data = self.read()

        for index, item in enumerate(data):
            if item.get(key) == value:
                del data[index]  
                self.write(data)
                return True

        return False

    def all(self):
        return self.read()
