import pandas as pd
from datetime import datetime

def transform_data(data):
    df = pd.DataFrame(data)

    # nettoyage prix
    df["price"] = df["price"].str.replace(r"[^\d.]", "", regex=True)
    df["price"] = df["price"].astype(float)

    # ajout date
    df["date"] = datetime.today().strftime("%Y-%m-%d")

    return df