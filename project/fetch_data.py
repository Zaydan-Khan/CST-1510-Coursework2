
"""
fetch_data.py - Get NOAA data and save it as data/raw.csv.

Run it: python fetch_data.py
"""

from pathlib import Path
from io import BytesIO

import pandas as pd
import requests


# Settings

URL = "https://www.fisheries.noaa.gov/s3/2023-06/EastCoast-Bottlenose-2017-2019.xlsx"

KEEP = [
    "National Database Number",
    "Common Name",
    "Observation Date",
    "Sex",
    "Age Class",
    "Observation Status"
]

RAW_FILE = Path(__file__).parent / "data" / "raw.csv"


# Functions

def get_data(url):

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return BytesIO(response.content)

    except requests.RequestException as error:
        print("Could not download the data:", error)
        return None


def make_table(file):

    return pd.read_excel(file, sheet_name="Dataset")


def tidy_data(df):

    missing_columns = [
        column for column in KEEP
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    df = df[KEEP].copy()

    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    df["Observation Date"] = pd.to_datetime(
        df["Observation Date"],
        errors="coerce"
    ).dt.strftime("%Y-%m-%d")

    return df


def save_data(df, path):

    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False)

    print(f"Saved {len(df)} rows to {path}")


# Run the data pipeline

if __name__ == "__main__":

    data = get_data(URL)

    if data is not None:

        table = make_table(data)
        table = tidy_data(table)

        print(table.head())

        save_data(table, RAW_FILE)
