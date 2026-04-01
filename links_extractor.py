from bs4 import BeautifulSoup
from fetcher import fetch_page


def extract_links(url):
    html = fetch_page(url)
    soup = BeautifulSoup(html, "html.parser")

    links = []

    cards = soup.find_all("article", class_="recipe-card-small")

    for card in cards:
        a_tag = card.find("a", href=True)
        if a_tag:
            link = a_tag["href"]
            links.append(link)

    # видаляємо дублікати
    return list(set(links))


if __name__ == "__main__":
    url = "https://klopotenko.com/deserty/"
    links = extract_links(url)

    print("TOTAL LINKS:", len(links))

    for link in links:
        print(link)