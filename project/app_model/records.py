
"""
records.py - Historical NOAA records and C-WORLD cases.
"""

import pandas as pd

from app_model.models import AnimalCase


TABLE = "records"


# Historical NOAA records

def load_csv(conn, csv_path):

    df = pd.read_csv(csv_path)

    df.to_sql(
        TABLE,
        conn,
        if_exists="replace",
        index=False
    )

    return len(df)


def get_columns(conn):

    cur = conn.cursor()

    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")

    return [column[0] for column in cur.description]


def get_all_records(conn):

    return pd.read_sql(
        f"SELECT rowid AS row_id, * FROM {TABLE}",
        conn
    )


def count_records(conn):

    cur = conn.cursor()

    cur.execute(f"SELECT COUNT(*) FROM {TABLE}")

    return cur.fetchone()[0]


def _check_column(conn, column):

    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):

    _check_column(conn, column)

    sql = (
        f"SELECT rowid AS row_id, * FROM {TABLE} "
        f"WHERE {column} LIKE ?"
    )

    return pd.read_sql(
        sql,
        conn,
        params=(f"%{text}%",)
    )


def update_record(conn, row_id, column, value):

    _check_column(conn, column)

    cur = conn.cursor()

    cur.execute(
        f'UPDATE {TABLE} SET "{column}" = ? WHERE rowid = ?',
        (value, row_id)
    )

    conn.commit()

    return cur.rowcount


def delete_record(conn, row_id):

    cur = conn.cursor()

    cur.execute(
        f"DELETE FROM {TABLE} WHERE rowid = ?",
        (row_id,)
    )

    conn.commit()

    return cur.rowcount


# C-WORLD registered cases

def get_all_cases(conn):

    return pd.read_sql(
        "SELECT * FROM cases",
        conn
    )


def add_case(conn, species, date, location, condition, notes):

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

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM cases WHERE id = ?",
        (case_id,)
    )

    conn.commit()

    return cur.rowcount


def update_record(conn, row_id, column, value):
    _check_column(conn, column)

    cur = conn.cursor()
    cur.execute(
        f'UPDATE {TABLE} SET "{column}" = ? WHERE rowid = ?',
        (value, row_id)
    )
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id):
    cur = conn.cursor()

    cur.execute(
        f"DELETE FROM {TABLE} WHERE rowid = ?",
        (row_id,)
    )
    conn.commit()
    return cur.rowcount
