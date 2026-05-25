import pandas as pd
import logging
from datetime import datetime


def transform_data(data):

    logging.info(
        "Transforming data"
    )

    df = pd.DataFrame(data)

    # nettoyer le prix
    df["price"] = (
        df["price"]
        .str.replace(r"[^\d.]", "", regex=True)
        .astype(float)
    )

    # ajouter date de scraping
    df["scrape_date"] = datetime.today().strftime(
        "%Y-%m-%d"
    )

    logging.info(
        "Transformation completed"
    )

    return df