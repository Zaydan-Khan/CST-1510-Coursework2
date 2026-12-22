
"""
main.py - C-WORLD home page. Register and log in here.

Run it: streamlit run main.py
"""

from pathlib import Path

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table, create_cases_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
from app_model.records import load_csv


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(page_title="C-WORLD", layout="wide")

init_session()


# --------------------------------------------------
# DATABASE INITIALISATION
# --------------------------------------------------

conn = connect_database()

create_user_table(conn)
create_cases_table(conn)

# Load historical NOAA records only if the table
# does not already exist. This prevents overwriting
# existing records on Streamlit reruns.

cur = conn.cursor()
cur.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table' AND name = 'records'
""")

records_table_exists = cur.fetchone() is not None

if not records_table_exists:
    csv_file = Path(__file__).parent / "data" / "raw.csv"

    if csv_file.exists():
        load_csv(conn, csv_file)
    else:
        st.error(
            "Historical NOAA dataset not found. "
            "Please check that data/raw.csv exists."
        )


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

st.title("C-WORLD")

st.write(
    "Wildlife Response and Rehabilitation Management System"
)


# --------------------------------------------------
# LOGGED-IN VIEW
# --------------------------------------------------

if st.session_state["logged_in"]:

    st.success(
        f"You are logged in as {st.session_state['username']}."
    )

    st.write(
        "Use the menu on the left: **Data**, "
        "**Dashboard** and **Manage**."
    )

    if st.button("Log out"):
        log_out()
        conn.close()
        st.rerun()


# --------------------------------------------------
# LOG IN / REGISTRATION VIEW
# --------------------------------------------------

else:

    login_tab, register_tab = st.tabs(["Log in", "Register"])

    # LOGIN
    with login_tab:

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button("Log in")

        if submitted:

            ok, message = login_user(conn, username, password)

            if ok:

                user = get_user(conn, username.strip())

                log_in(user[1], user[3])

                conn.close()
                st.rerun()

            else:
                st.error(message)

    # REGISTRATION
    with register_tab:

        with st.form("register_form"):

            new_name = st.text_input("Choose a username")

            new_password = st.text_input(
                "Choose a password (8+ characters)",
                type="password"
            )

            confirm = st.text_input(
                "Confirm password",
                type="password"
            )

            registered = st.form_submit_button("Register")

        if registered:

            if new_password != confirm:

                st.error("The two passwords do not match.")

            else:

                ok, message = register_user(
                    conn,
                    new_name,
                    new_password
                )

                if ok:
                    st.success(message)
                else:
                    st.error(message)


# --------------------------------------------------
# CLOSE DATABASE CONNECTION
# --------------------------------------------------

conn.close()
