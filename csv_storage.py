import csv
import os
from dataclasses import fields

def save_items_to_csv(items, file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    if not items:
        print("Немає даних для збереження")
        return

    # Заголовки CSV з dataclass
    fieldnames = [f.name for f in fields(items[0])]

    with open(file_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for item in items:
            writer.writerow(item.__dict__)

    print(f"Усі дані збережено у файл '{file_path}'")