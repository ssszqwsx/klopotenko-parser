import csv
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# --- Налаштування браузера ---
options = Options()
options.add_argument("--start-maximized")
options.page_load_strategy = 'eager'  # не чекаємо повного завантаження всіх ресурсів
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
driver.set_page_load_timeout(60)  # максимум 60 секунд на завантаження сторінки

url = "https://klopotenko.com/deserty/"
driver.get(url)

# --- Чекаємо появи перших рецептів ---
try:
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "article.recipe-card-small"))
    )
except:
    print("Сторінка не завантажилася повністю.")
    driver.quit()
    exit()

print("Починаємо підвантаження всіх десертів...")

# --- Підвантажуємо всі рецепти ---
while True:
    try:
        load_more_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "load-more"))
        )
        # Використовуємо JS click, щоб уникнути ElementNotInteractableException
        driver.execute_script("arguments[0].click();", load_more_button)
        time.sleep(2)  # чекаємо підвантаження нових карточок
    except:
        print("Кнопка 'Більше рецептів' більше не відображається. Завершуємо підвантаження.")
        break

# --- Збираємо всі десерти ---
dessert_cards = driver.find_elements(By.CSS_SELECTOR, "article.recipe-card-small")
desserts = []

for card in dessert_cards:
    try:
        title = card.find_element(By.CSS_SELECTOR, "div.card-title").text.strip()
        link = card.find_element(By.CSS_SELECTOR, "a.text-decoration-none").get_attribute("href")
        desserts.append({"title": title, "link": link})
    except:
        continue

driver.quit()

# --- Вивід у консоль ---
print(f"Знайдено {len(desserts)} десертів:")
for d in desserts:
    print(d["title"], "-", d["link"])

# --- Зберігаємо у CSV ---
with open("deserty.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["title", "link"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for d in desserts:
        writer.writerow(d)

print("Усі десерти збережено у файл 'deserty.csv'.")