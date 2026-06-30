import requests
from bs4 import BeautifulSoup
import pandas as pd

all_books = []

for page in range(1, 51):

    if page == 1:
        url = "http://books.toscrape.com/"
    else:
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"

    # print(f"Scraping Page {page}")

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "lxml")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        availability = book.find("p", class_="instock availability").text.strip()

        rating = book.find("p", class_="star-rating")["class"][1]

        all_books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

print("Total Books:", len(all_books))

df = pd.DataFrame(all_books)

df.to_csv("data/books.csv", index=False)

df.to_json("data/books.json", orient="records", indent=4)

print("Data saved successfully!")