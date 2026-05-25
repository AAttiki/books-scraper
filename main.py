import logging
import time

from scraper import scrape_books
from transform import transform_data


# configuration des logs
logging.basicConfig(
    level=logging.INFO,

    format="%(asctime)s - %(levelname)s - %(message)s",

    handlers=[

        # sauvegarde dans un fichier
        logging.FileHandler(
            "logs/pipeline.log"
        ),

        # visible dans docker logs
        logging.StreamHandler()
    ]
)


def main():

    start_time = time.time()

    logging.info("Pipeline started")

    # scraping
    data = scrape_books()

    if not data:

        logging.error(
            "No data collected"
        )

        return

    logging.info(
        f"{len(data)} books scraped"
    )

    # transformation
    logging.info(
        "Starting transformation"
    )

    df = transform_data(data)

    logging.info(
        f"{len(df)} rows transformed"
    )

    # export csv
    df.to_csv(
        "books.csv",
        index=False,
        encoding="utf-8"
    )

    logging.info(
        "CSV exported successfully"
    )

    # temps d'exécution
    execution_time = round(
        time.time() - start_time,
        2
    )

    logging.info(
        f"Pipeline finished in {execution_time} seconds"
    )

    print(df.head())


if __name__ == "__main__":

    main()