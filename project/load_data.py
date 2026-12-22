
"""
load_data.py - Fill the database.

Run it: python load_data.py
"""

from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table, create_cases_table


DATA_FOLDER = Path(__file__).parent / "data"


if __name__ == "__main__":

    conn = connect_database()

    create_user_table(conn)
    create_cases_table(conn)

    csv_file = DATA_FOLDER / "raw.csv"

    if csv_file.exists():

        load_csv(conn, csv_file)

        print(
            f"Loaded {count_records(conn)} historical records."
        )

    else:

        print("data/raw.csv not found - run fetch_data.py first.")

    conn.close()
