import requests
from bs4 import BeautifulSoup
import logging
import time

MAX_RETRIES = 3


def scrape_books():

    all_data = []

    logging.info("Starting scraping process")

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    for page in range(1, 51):

        url = f"http://books.toscrape.com/catalogue/page-{page}.html"

        response = None

        # retry system
        for attempt in range(MAX_RETRIES):

            try:

                logging.info(
                    f"Page {page} - Attempt {attempt + 1}"
                )

                response = requests.get(
                    url,
                    timeout=10
                )

                # vérifie les erreurs HTTP
                response.raise_for_status()

                logging.info(
                    f"Page {page} loaded successfully"
                )

                break

            except requests.exceptions.Timeout:

                logging.error(
                    f"Timeout on page {page}"
                )

            except requests.exceptions.ConnectionError:

                logging.error(
                    f"Connection error on page {page}"
                )

            except requests.exceptions.HTTPError:

                logging.error(
                    f"HTTP error on page {page}"
                )

            except Exception as e:

                logging.error(
                    f"Unexpected error on page {page}: {e}"
                )

            time.sleep(2)

        # si aucune tentative ne marche
        if response is None:

            logging.error(
                f"Skipping page {page}"
            )

            continue

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        books = soup.find_all(
            "article",
            class_="product_pod"
        )

        logging.info(
            f"{len(books)} books found on page {page}"
        )

        for book in books:

            try:

                title = book.h3.a["title"]

                price = book.find(
                    "p",
                    class_="price_color"
                ).text

                rating = rating_map[
                    book.find("p")["class"][1]
                ]

                link = book.h3.a["href"]

                book_url = (
                    "http://books.toscrape.com/catalogue/"
                    + link
                )

                # requête page détail livre
                book_response = requests.get(
                    book_url,
                    timeout=10
                )

                book_response.raise_for_status()

                book_soup = BeautifulSoup(
                    book_response.text,
                    "html.parser"
                )

                category = (
                    book_soup
                    .find("ul", class_="breadcrumb")
                    .find_all("a")[2]
                    .text
                )

                all_data.append({
                    "title": title,
                    "price": price,
                    "rating": rating,
                    "category": category
                })

            except AttributeError:

                logging.warning(
                    "Missing HTML element"
                )

            except Exception as e:

                logging.error(
                    f"Error on one book: {e}"
                )

    logging.info(
        f"Scraping completed - {len(all_data)} books collected"
    )

    return all_data