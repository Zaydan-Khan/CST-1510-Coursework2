
"""
PROTECTING A PAGE
====================
Everything below the login gate is invisible until session_state says
otherwise.
Run: streamlit run 02_protecting_a_page.py
"""

import streamlit as st

from app_model.session import require_login


# --- 1. Fake login toggle, standing in for a real login form -----------

if st.sidebar.button("Log in (demo)"):
    st.session_state.logged_in = True

if st.sidebar.button("Log out (demo)"):
    st.session_state.logged_in = False


# --- 2. The login gate -------------------------------------------------

require_login()


# --- 3. Protected dashboard --------------------------------------------

st.title("Protected Dashboard")

st.write("If you can see this, you are logged in.")

st.success("Access granted!")

st.write("This dashboard is only visible to logged-in users.")


# --- 4. Explanation -----------------------------------------------------

st.write(
    "st.stop() stops the rest of the script from running when "
    "the user is not logged in."
)


# --- TRY IT COMPLETED ---------------------------------------------------
