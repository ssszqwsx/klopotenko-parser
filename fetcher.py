import requests
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def fetch_page(url):
    time.sleep(1)  # затримка

    response = requests.get(url, headers=HEADERS, timeout=10)

    if response.status_code != 200:
        raise Exception(f"Error: {response.status_code}")

    return response.text


if __name__ == "__main__":
    url = "https://klopotenko.com/"
    html = fetch_page(url)
    print(len(html))