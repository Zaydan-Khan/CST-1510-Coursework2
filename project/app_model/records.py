
"""
records.py - Historical NOAA records and C-WORLD cases.
"""

import pandas as pd

from app_model.models import AnimalCase


TABLE = "records"


# HISTORICAL NOAA RECORDS

def load_csv(conn, csv_path):
    """Load historical NOAA records from a CSV file."""
    df = pd.read_csv(csv_path)

    df.to_sql(
        TABLE,
        conn,
        if_exists="replace",
        index=False
    )

    return len(df)


def get_columns(conn):
    """Return the column names in the historical records table."""
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")

    return [column[0] for column in cur.description]


def get_all_records(conn):
    """Return all historical records, including their SQLite row IDs."""
    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {TABLE}",
        conn
    )


def count_records(conn):
    """Return the total number of historical records."""
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")

    return cur.fetchone()[0]


def _check_column(conn, column):
    """Check that a requested column exists."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Search a selected column using partial text matching."""
    _check_column(conn, column)

    sql = (
        f'SELECT rowid AS row_id, * FROM {TABLE} '
        f'WHERE "{column}" LIKE ?'
    )

    return pd.read_sql(
        sql,
        conn,
        params=(f"%{text}%",)
    )


def update_record(conn, row_id, column, value):
    """Update a field in a historical record."""
    _check_column(conn, column)

    cur = conn.cursor()

    cur.execute(
        f'UPDATE {TABLE} SET "{column}" = ? WHERE rowid = ?',
        (value, row_id)
    )

    conn.commit()

    return cur.rowcount


def delete_record(conn, row_id):
    """Delete a historical record using its SQLite row ID."""
    cur = conn.cursor()

    cur.execute(
        f"DELETE FROM {TABLE} WHERE rowid = ?",
        (row_id,)
    )

    conn.commit()

    return cur.rowcount


# C-WORLD REGISTERED CASES

def get_all_cases(conn):
    """Return all user-registered wildlife cases."""
    return pd.read_sql(
        "SELECT * FROM cases",
        conn
    )


def add_case(conn, species, date, location, condition, notes):
    """Create and store a new wildlife case."""
    case = AnimalCase(
        species,
        date,
        location,
        condition,
        notes
    )

    cur = conn.cursor()

    cur.execute("""
        INSERT INTO cases
        (species, observation_date, location, condition, status, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        case.species,
        case.date,
        case.location,
        case.condition,
        case.status,
        case.notes
    ))

    conn.commit()


def update_case(
    conn, case_id, species, date,
    location, condition, status, notes
):
    """Update an existing registered wildlife case."""
    cur = conn.cursor()

    cur.execute("""
        UPDATE cases
        SET species = ?,
            observation_date = ?,
            location = ?,
            condition = ?,
            status = ?,
            notes = ?
        WHERE id = ?
    """, (
        species,
        date,
        location,
        condition,
        status,
        notes,
        case_id
    ))

    conn.commit()

    return cur.rowcount


def delete_case(conn, case_id):
    """Delete a registered wildlife case."""
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM cases WHERE id = ?",
        (case_id,)
    )

    conn.commit()

    return cur.rowcount
