
"""
pages/2_Third_page.py - a third page in the multipage app.
"""

import streamlit as st

st.set_page_config(page_title="Third page")
st.title("Third page")

# Stop the page unless the user has counted at least one visit.
if st.session_state.get("visits", 0) <= 0:
    st.warning("Go to the home page and press the button first.")
    st.stop()

st.write("Visits counted on the home page:", st.session_state["visits"])
st.success("You have successfully opened the third page.")
