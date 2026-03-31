from scraper import scrape_books
from transform import transform_data

def main():
    data = scrape_books()  # 🔥 IMPORTANT
    df = transform_data(data)

    print(df.head())

    df.to_csv("books.csv", index=False)

if __name__ == "__main__":
    main()