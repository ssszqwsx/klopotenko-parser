from bs4 import BeautifulSoup
from fetcher import fetch_page
from model.dessert_item import Dessert

def parse_page(url):
    html = fetch_page(url)
    soup = BeautifulSoup(html, "html.parser")

    # Назва
    title_tag = soup.find("h1", class_="item-title")
    title = title_tag.text.strip() if title_tag else ""

    # Інгредієнти
    ingredients = []
    ingredients_block = soup.find("div", class_="ingredient-list")
    if ingredients_block:
        items = ingredients_block.find_all("div", attrs={"for": True})
        for item in items:
            text = item.text.strip()
            if text:
                ingredients.append(text)

    # Кроки приготування
    steps = []
    steps_block = soup.find("div", class_="direction-wrap")
    if steps_block:
        step_items = steps_block.find_all("div", class_="step-text")
        for step in step_items:
            text = step.text.strip()
            if text:
                steps.append(text)

    # Повертаємо dataclass замість dict
    return Dessert(title=title, ingredients=ingredients, steps=steps, url=url)


if __name__ == "__main__":
    url = "https://klopotenko.com/idealnyj-desert-bez-vypichky-trajf-snikers-vid-yevgena-klopotenka/"
    dessert = parse_page(url)
    print(dessert)