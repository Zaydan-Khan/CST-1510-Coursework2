import sqlite3
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "cetaceans.sqlite"
CSV_PATH = ROOT / "data" / "species.csv"

COLUMNS = ["common_name", "scientific_name", "suborder", "family", "genus", "max_length_m",
           "max_mass_kg", "diet", "feeding_strategy", "habitat", "distribution",
           "social_behavior", "conservation_status", "population_trend", "notes", "source"]

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS species (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            common_name TEXT NOT NULL,
            scientific_name TEXT UNIQUE NOT NULL,
            suborder TEXT, family TEXT, genus TEXT,
            max_length_m REAL, max_mass_kg REAL,
            diet TEXT, feeding_strategy TEXT, habitat TEXT, distribution TEXT,
            social_behavior TEXT, conservation_status TEXT, population_trend TEXT,
            notes TEXT, source TEXT
        )""")
        count = con.execute("SELECT COUNT(*) FROM species").fetchone()[0]
        if count == 0 and CSV_PATH.exists():
            df = pd.read_csv(CSV_PATH).fillna("")
            df = df[[c for c in COLUMNS if c in df.columns]]
            df.to_sql("species", con, if_exists="append", index=False)

def get_species():
    init_db()
    with connect() as con:
        return pd.read_sql_query("SELECT * FROM species ORDER BY common_name", con)

def add_species(record):
    values = {c: record.get(c, "") for c in COLUMNS}
    with connect() as con:
        con.execute(f"INSERT OR REPLACE INTO species ({','.join(COLUMNS)}) VALUES ({','.join('?' for _ in COLUMNS)})",
                    [values[c] for c in COLUMNS])
