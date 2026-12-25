"""CodeAlpha Task 1: Web Scraping."""
import os
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/catalogue/page-1.html"
ratings = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
books = []

while url:
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    for card in soup.select("article.product_pod"):
        books.append({
            "title": card.h3.a["title"],
            "price_gbp": float(card.select_one(".price_color").text.lstrip("£")),
            "rating": ratings[card.select_one("p.star-rating")["class"][1]],
            "availability": card.select_one(".availability").text.strip(),
        })

    print(len(books), "books collected")
    next_link = soup.select_one("li.next a")
    url = urljoin(url, next_link["href"]) if next_link else None

folder = os.path.dirname(os.path.abspath(__file__))
pd.DataFrame(books).to_csv(os.path.join(folder, "books.csv"), index=False)
print("Saved books.csv")
