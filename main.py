from klopotenko_deserty import desserts  # список словників з title + link
from item_parser import parse_page
from csv_storage import save_items_to_csv

all_desserts = []

print("Починаємо парсинг усіх десертів...")
for i, d in enumerate(desserts, start=1):
    print(f"[{i}/{len(desserts)}] Парсимо: {d['title']}")
    dessert_obj = parse_page(d["link"])
    all_desserts.append(dessert_obj)

print("Зберігаємо усі десерти у CSV...")
save_items_to_csv(all_desserts, "output/deserty_final.csv")