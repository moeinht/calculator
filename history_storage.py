import json
from pathlib import Path


class History_storage:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def save(self, datas):
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(datas, file, indent=4, ensure_ascii=False)

    def load(self):
        if not self.file_path.exists():
            return []

        with self.file_path.open("r", encoding="utf-8") as file:
            return json.load(file)
