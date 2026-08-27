import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    print("Website accessed successfully!")

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    data = []

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.strip()

        data.append([title, price])

    with open("data_scraped.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Book Title", "Price"])

        writer.writerows(data)

    print("Data scraped successfully!")
    print("Total books:", len(data))
    print("Data saved to data_scraped.csv")

else:
    print("Failed to access the website.")
    print("Status code:", response.status_code)