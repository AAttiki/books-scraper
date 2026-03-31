import requests
from bs4 import BeautifulSoup

def scrape_books():
    all_data = []

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    for page in range(1, 51):
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"
        
        try:
            response = requests.get(url)
            response.raise_for_status()  # 🔥 vérifie erreur HTTP

            soup = BeautifulSoup(response.text, "html.parser")
            books = soup.find_all("article", class_="product_pod")

            for book in books:
                try:
                    title = book.h3.a["title"]
                    price = book.find("p", class_="price_color").text
                    rating = rating_map[book.find("p")["class"][1]]

                    link = book.h3.a["href"]
                    book_url = "http://books.toscrape.com/catalogue/" + link

                    book_response = requests.get(book_url)
                    book_response.raise_for_status()

                    book_soup = BeautifulSoup(book_response.text, "html.parser")
                    category = book_soup.find("ul", class_="breadcrumb").find_all("a")[2].text

                    all_data.append({
                        "title": title,
                        "price": price,
                        "rating": rating,
                        "category": category
                    })

                except Exception as e:
                    print(f"Erreur sur un livre: {e}")

        except Exception as e:
            print(f"Erreur page {page}: {e}")

    return all_data