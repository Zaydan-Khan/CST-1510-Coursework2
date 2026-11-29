
"""
fetch_data.py - Week 8: Get data from an API and save it as DATA/raw.csv.

Run it using: python3 fetch_data.py
"""

from pathlib import Path
import pandas as pd
import requests


# STEP 1: Choose the API

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None


# STEP 5: Choose and tidy the columns

RENAME = {}

KEEP = [
    "country",
    "continent",
    "cases",
    "deaths",
    "recovered",
    "tests",
    "population",
    "active"
]

MUST_HAVE = ["cases", "continent"]


# Where the CSV file will be saved

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# STEP 2: Get data from the API

def get_data(url, params):
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


# STEP 3 and 4: Turn the API data into a table

def make_table(data, records_key):
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


# STEP 5: Clean the data

def tidy_data(df):
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df


# STEP 6: Save the data as a CSV file

def save_data(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


# Run the whole process

if __name__ == "__main__":
    data = get_data(URL, PARAMS)

    if data is not None:
        table = make_table(data, RECORDS_KEY)
        tidy = tidy_data(table)

        print(tidy.head())

        save_data(tidy, RAW_FILE)
