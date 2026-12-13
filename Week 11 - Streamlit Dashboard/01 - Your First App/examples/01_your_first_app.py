
"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run: streamlit run 01_your_first_app.py
"""

import streamlit as st


# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Ops Console")
st.title("My Title")

st.write("Header 1")
st.write("Header 2")

st.header("Welcome")
st.write("This app monitors real repository data.")


# --- 2. Slider and displaying its value -----------------------------

sl = st.slider("Choose a number", 10, 65)
st.write("Slider value:", sl)


# --- 3. Markdown works too ------------------------------------------

st.markdown("**Bold**, *italic*, and `code` all work here.")


# --- 4. st.write is the swiss-army display tool ----------------------

st.write("It handles text, numbers,")
st.write({"repos": 5, "flagged": 2})
st.write([1, 2, 3])


# --- 5. Every st.write() call appears in order ----------------------

st.write("This line...")
st.write("...comes after the one above, on the page, exactly like the code.")
st.write("This is the third line.")


# --- 6. Same idea, three fields -------------------------------------

# AI / Data Science
st.write("A dashboard someone can open without running any Python themselves.")

# Cyber Security
st.write("An incident console a non-technical colleague can actually use.")

# IT
st.write("A status page anyone on the team can check, not just you.")


# --- TRY IT ----------------------------------------------------------

# This app demonstrates titles, text, sliders, markdown and the order
# in which Streamlit displays elements on the page.
