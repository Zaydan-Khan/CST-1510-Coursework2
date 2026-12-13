
"""
FORMS AND SESSION STATE
==========================
Turning registration and login into real web forms.
Run: streamlit run 01_forms_and_session_state.py
"""

import streamlit as st
import bcrypt


# --- 1. In-memory user store -------------------------------------------

if "users" not in st.session_state:
    st.session_state.users = {}


# --- 2. Registration function -------------------------------------------

def register(username, password):
    if username in st.session_state.users:
        return False

    st.session_state.users[username] = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    return True


# --- 3. Login function -------------------------------------------------

def login(username, password):
    hashed = st.session_state.users.get(username)

    if hashed is None:
        return False

    return bcrypt.checkpw(password.encode(), hashed)


# --- 4. Initialise login state -----------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# --- 5. Topic 3 Challenge: Protected page -------------------------------

st.title("User Authentication")


if st.session_state.logged_in:

    st.success("You are logged in!")

    st.title("Protected Dashboard")

    st.write("Welcome! You have successfully logged in.")
    st.write("Shared dataset unlocked.")
    st.write("Incident console unlocked.")
    st.write("Monitoring dashboard unlocked.")

    st.stop()


# --- 6. Registration form -----------------------------------------------

st.subheader("Register")

with st.form("register_form"):

    new_username = st.text_input("Choose a username")

    new_password = st.text_input(
        "Choose a password",
        type="password"
    )

    register_submitted = st.form_submit_button("Register")


if register_submitted:

    if register(new_username, new_password):
        st.success(f"Registered {new_username}.")

    else:
        st.error("That username is already taken.")


# --- 7. Login form ------------------------------------------------------

st.subheader("Log in")

with st.form("login_form"):

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    login_submitted = st.form_submit_button("Log in")


if login_submitted:

    if login(username, password):

        st.session_state.logged_in = True

        st.rerun()

    else:
        st.error("Incorrect login.")


# --- 8. Explanation -----------------------------------------------------

st.write(
    "Form inputs do not trigger a rerun on every keystroke because "
    "Streamlit waits until the form's submit button is pressed."
)
