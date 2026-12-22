
import sqlite3
import pytest

from app_model.schema import create_user_table
from app_model.users import (
    generate_hash,
    is_valid_hash,
    register_user,
    login_user,
    get_user,
    get_all_users,
    update_role,
    delete_user,
)
from app_model.models import (
    WildlifeRecord,
    AnimalCase,
    HistoricalStranding,
)


# --------------------------------------------------
# DATABASE FIXTURE
# --------------------------------------------------

@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    create_user_table(connection)

    yield connection

    connection.close()


# --------------------------------------------------
# PASSWORD TESTS
# --------------------------------------------------

def test_generate_hash_returns_string():
    hashed = generate_hash("Dolphin123")

    assert isinstance(hashed, str)
    assert hashed != "Dolphin123"


def test_password_hash_verifies_correct_password():
    hashed = generate_hash("Dolphin123")

    assert is_valid_hash("Dolphin123", hashed)


def test_password_hash_rejects_wrong_password():
    hashed = generate_hash("Dolphin123")

    assert not is_valid_hash("WrongPassword", hashed)


# --------------------------------------------------
# REGISTRATION TESTS
# --------------------------------------------------

def test_register_user_successfully(conn):
    success, message = register_user(
        conn, "researcher", "Dolphin123"
    )

    assert success is True
    assert "Registered" in message

    user = get_user(conn, "researcher")

    assert user is not None
    assert user[1] == "researcher"
    assert user[2] != "Dolphin123"


def test_register_user_strips_username(conn):
    success, message = register_user(
        conn, "  researcher  ", "Dolphin123"
    )

    assert success is True
    assert get_user(conn, "researcher") is not None


def test_register_user_rejects_empty_username(conn):
    success, message = register_user(
        conn, "   ", "Dolphin123"
    )

    assert success is False
    assert "Username" in message


def test_register_user_rejects_short_password(conn):
    success, message = register_user(
        conn, "researcher", "short"
    )

    assert success is False
    assert "8 characters" in message


def test_register_user_rejects_duplicate_username(conn):
    register_user(conn, "researcher", "Dolphin123")

    success, message = register_user(
        conn, "researcher", "AnotherPassword123"
    )

    assert success is False
    assert "already taken" in message


# --------------------------------------------------
# LOGIN TESTS
# --------------------------------------------------

def test_login_with_correct_credentials(conn):
    register_user(conn, "researcher", "Dolphin123")

    success, message = login_user(
        conn, "researcher", "Dolphin123"
    )

    assert success is True
    assert "Welcome" in message


def test_login_rejects_wrong_password(conn):
    register_user(conn, "researcher", "Dolphin123")

    success, message = login_user(
        conn, "researcher", "WrongPassword"
    )

    assert success is False
    assert "Wrong username or password" in message


def test_login_rejects_unknown_username(conn):
    success, message = login_user(
        conn, "unknown", "Dolphin123"
    )

    assert success is False


# --------------------------------------------------
# USER MANAGEMENT TESTS
# --------------------------------------------------

def test_get_all_users(conn):
    register_user(conn, "researcher1", "Dolphin123")
    register_user(conn, "researcher2", "Whale12345")

    users = get_all_users(conn)

    assert len(users) == 2


def test_update_user_role(conn):
    register_user(conn, "researcher", "Dolphin123")

    update_role(conn, "researcher", "admin")

    user = get_user(conn, "researcher")

    assert user[3] == "admin"


def test_delete_user(conn):
    register_user(conn, "researcher", "Dolphin123")

    delete_user(conn, "researcher")

    assert get_user(conn, "researcher") is None


# --------------------------------------------------
# WILDLIFE RECORD CLASS TESTS
# --------------------------------------------------

def test_wildlife_record_initialisation():
    record = WildlifeRecord(
        "Bottlenose Dolphin",
        "2025-06-10",
        "Florida"
    )

    assert record.species == "Bottlenose Dolphin"
    assert record.date == "2025-06-10"
    assert record.location == "Florida"


def test_wildlife_record_display_info():
    record = WildlifeRecord(
        "Bottlenose Dolphin",
        "2025-06-10",
        "Florida"
    )

    assert record.display_info() == "Bottlenose Dolphin - Florida"


# --------------------------------------------------
# ANIMAL CASE CLASS TESTS
# --------------------------------------------------

def test_animal_case_inherits_wildlife_record():
    case = AnimalCase(
        "Common Dolphin",
        "2025-07-12",
        "Abu Dhabi",
        "Injured",
        "Requires assessment"
    )

    assert isinstance(case, WildlifeRecord)
    assert case.species == "Common Dolphin"
    assert case.location == "Abu Dhabi"


def test_animal_case_default_status():
    case = AnimalCase(
        "Bottlenose Dolphin",
        "2025-06-10",
        "Florida",
        "Alive",
        "Under observation"
    )

    assert case.status == "Open"


def test_animal_case_to_dict():
    case = AnimalCase(
        "Bottlenose Dolphin",
        "2025-06-10",
        "Florida",
        "Injured",
        "Needs veterinary assessment"
    )

    result = case.to_dict()

    assert result["species"] == "Bottlenose Dolphin"
    assert result["condition"] == "Injured"
    assert result["notes"] == "Needs veterinary assessment"


# --------------------------------------------------
# HISTORICAL STRANDING CLASS TESTS
# --------------------------------------------------

def test_historical_stranding_attributes():
    record = HistoricalStranding(
        "Bottlenose Dolphin",
        "2018-04-15",
        "North Carolina",
        "NOAA-123",
        "Female",
        "Adult"
    )

    assert isinstance(record, WildlifeRecord)
    assert record.database_number == "NOAA-123"
    assert record.sex == "Female"
    assert record.age_class == "Adult"


def test_historical_stranding_overrides_display_info():
    record = HistoricalStranding(
        "Bottlenose Dolphin",
        "2018-04-15",
        "North Carolina",
        "NOAA-123",
        "Female",
        "Adult"
    )

    assert record.display_info() == (
        "NOAA Record: NOAA-123 | "
        "Bottlenose Dolphin | North Carolina"
    )
