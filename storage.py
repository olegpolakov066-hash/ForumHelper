import json
from pathlib import Path


class Storage:

    def __init__(self, filename="templates.json"):
        self.file = Path(filename)

    def load(self):

        if not self.file.exists():
            self.save([])
            return []

        try:
            with open(self.file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []

    def save(self, templates):

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(
                templates,
                f,
                ensure_ascii=False,
                indent=4
            )

    def add(self, template):

        data = self.load()

        if "favorite" not in template:
            template["favorite"] = False

        data.append(template)

        self.save(data)

    def update(self, index, template):

        data = self.load()

        if 0 <= index < len(data):

            if "favorite" not in template:
                template["favorite"] = data[index].get(
                    "favorite",
                    False
                )

            data[index] = template

            self.save(data)

    def remove(self, index):

        data = self.load()

        if 0 <= index < len(data):
            data.pop(index)

        self.save(data)

    def toggle_favorite(self, index):

        data = self.load()

        if 0 <= index < len(data):

            data[index]["favorite"] = not data[index].get(
                "favorite",
                False
            )

        self.save(data)

    def categories(self):

        categories = {"Все"}

        for template in self.load():
            categories.add(template["category"])

        return sorted(categories)

    def favorites(self):

        return [
            template
            for template in self.load()
            if template.get("favorite", False)
        ]

    def backup(self, filename="backup_templates.json"):

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(
                self.load(),
                f,
                ensure_ascii=False,
                indent=4
            )