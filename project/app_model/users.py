
"""
users.py - User registration, login and account management.
"""

import sqlite3
import bcrypt


# Password functions

def generate_hash(password):

    byte_password = password.encode("utf-8")

    salt = bcrypt.gensalt()

    hashed = bcrypt.hashpw(byte_password, salt)

    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):

    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# Database operations

def add_user(conn, username, password_hash, role="user"):

    cur = conn.cursor()

    cur.execute("""
        INSERT INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
    """, (username, password_hash, role))

    conn.commit()


def get_user(conn, username):

    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    return cur.fetchone()


def get_all_users(conn):

    cur = conn.cursor()

    cur.execute("SELECT * FROM users")

    return cur.fetchall()


def update_role(conn, username, new_role):

    cur = conn.cursor()

    cur.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (new_role, username)
    )

    conn.commit()


def delete_user(conn, username):

    cur = conn.cursor()

    cur.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    conn.commit()


# Registration and login

def register_user(conn, username, password):

    username = username.strip()

    if username == "":
        return False, "Username cannot be empty."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    try:

        add_user(
            conn,
            username,
            generate_hash(password)
        )

    except sqlite3.IntegrityError:

        return False, "That username is already taken."

    return True, "Registered. You can log in now."


def login_user(conn, username, password):

    user = get_user(conn, username.strip())

    if user is not None and is_valid_hash(password, user[2]):

        return True, "Welcome back!"

    return False, "Wrong username or password."
