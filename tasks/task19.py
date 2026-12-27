import requests
from bs4 import BeautifulSoup

r = requests.get("https://books.toscrape.com")
soup = BeautifulSoup(r.text, "html.parser")
books = soup.find_all("article", class_="product_pod")

print(f"Найдено книг: {len(books)}")

with open("книги.txt", "w", encoding="utf-8") as f:
    for book in books:
        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").get_text().replace("Â", "")
        rating = book.find("p", class_="star-rating")["class"][1]
        print(title, "—", price, "—", rating)
        f.write(f"{title} — {price} — {rating}\n")