
import sqlite3
import pandas as pd
import pytest

from app_model.schema import create_cases_table
from app_model.records import (
    load_csv,
    get_columns,
    get_all_records,
    count_records,
    search_records,
    update_record,
    delete_record,
    get_all_cases,
    add_case,
    update_case,
    delete_case
)


@pytest.fixture
def conn():
    """Create a temporary in-memory database for each test."""
    connection = sqlite3.connect(":memory:")

    create_cases_table(connection)

    yield connection

    connection.close()


@pytest.fixture
def records(conn):
    """Insert sample historical records for testing."""
    df = pd.DataFrame([
        {
            "National Database Number": "1001",
            "Common Name": "Bottlenose dolphin",
            "Observation Date": "2018-05-10",
            "Sex": "Female",
            "Age Class": "Adult",
            "Observation Status": "Alive"
        },
        {
            "National Database Number": "1002",
            "Common Name": "Common dolphin",
            "Observation Date": "2019-06-12",
            "Sex": "Male",
            "Age Class": "Juvenile",
            "Observation Status": "Dead"
        }
    ])

    df.to_sql("records", conn, index=False, if_exists="replace")

    return df


def test_load_csv(conn, tmp_path):
    df = pd.DataFrame({
        "Common Name": ["Bottlenose dolphin"],
        "Sex": ["Female"]
    })

    csv_file = tmp_path / "sample.csv"
    df.to_csv(csv_file, index=False)

    result = load_csv(conn, csv_file)

    assert result == 1
    assert count_records(conn) == 1


def test_get_columns(conn, records):
    columns = get_columns(conn)

    assert "Common Name" in columns
    assert "Sex" in columns


def test_get_all_records(conn, records):
    result = get_all_records(conn)

    assert len(result) == 2
    assert "row_id" in result.columns


def test_count_records(conn, records):
    assert count_records(conn) == 2


def test_search_records(conn, records):
    result = search_records(conn, "Common Name", "bottlenose")

    assert len(result) == 1
    assert result.iloc[0]["Common Name"] == "Bottlenose dolphin"


def test_search_invalid_column(conn, records):
    with pytest.raises(ValueError):
        search_records(conn, "Invalid Column", "test")


def test_update_record(conn, records):
    result = update_record(
        conn, 1, "Common Name", "Blue whale"
    )

    assert result == 1

    updated = get_all_records(conn)

    assert updated.iloc[0]["Common Name"] == "Blue whale"


def test_delete_record(conn, records):
    result = delete_record(conn, 1)

    assert result == 1
    assert count_records(conn) == 1


def test_add_case(conn):
    add_case(
        conn,
        "Bottlenose dolphin",
        "2026-12-22",
        "Dubai",
        "Injured",
        "Test case"
    )

    cases = get_all_cases(conn)

    assert len(cases) == 1
    assert cases.iloc[0]["species"] == "Bottlenose dolphin"


def test_update_case(conn):
    add_case(
        conn,
        "Bottlenose dolphin",
        "2026-12-22",
        "Dubai",
        "Injured",
        "Test case"
    )

    result = update_case(
        conn, 1,
        "Common dolphin",
        "2026-12-23",
        "Abu Dhabi",
        "Alive",
        "Under Review",
        "Updated case"
    )

    assert result == 1

    cases = get_all_cases(conn)

    assert cases.iloc[0]["species"] == "Common dolphin"
    assert cases.iloc[0]["status"] == "Under Review"


def test_delete_case(conn):
    add_case(
        conn,
        "Bottlenose dolphin",
        "2026-12-22",
        "Dubai",
        "Injured",
        "Test case"
    )

    result = delete_case(conn, 1)

    assert result == 1
    assert len(get_all_cases(conn)) == 0
