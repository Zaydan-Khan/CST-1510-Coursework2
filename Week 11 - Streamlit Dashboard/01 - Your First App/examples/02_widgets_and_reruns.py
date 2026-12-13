
"""
WIDGETS AND THE RERUN MODEL
==============================
The single most important idea in Streamlit: every interaction reruns your
WHOLE script, top to bottom.
Run: streamlit run 02_widgets_and_reruns.py
"""

import streamlit as st


# --- 1. Widgets return their current value ---------------------------

name = st.text_input("Your name")
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["router", "switch", "access point"])

st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")


# --- 2. Moving a widget reruns the ENTIRE script --------------------

if st.button("Scan now"):
    st.write("Scanning...")


# --- 3. The catch: ordinary variables reset on every rerun -----------

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)


# --- 4. Second counter that decreases -------------------------------

if "count_down" not in st.session_state:
    st.session_state.count_down = 0

if st.button("Decrease one"):
    st.session_state.count_down -= 1

st.write("Countdown:", st.session_state.count_down)


# --- 5. Checkbox exercise --------------------------------------------

checked = st.checkbox("I have completed this task")

st.write("Checkbox checked:", checked)


# --- 6. Topic 1 Challenge --------------------------------------------

st.title("Topic 1 Challenge")

challenge_name = st.text_input("Enter your name")

if "click_count" not in st.session_state:
    st.session_state.click_count = 0

if st.button("Click me"):
    st.session_state.click_count += 1

st.write("Your name is:", challenge_name)
st.write("Button clicks:", st.session_state.click_count)


# --- 7. Explanation --------------------------------------------------

st.write(
    "A plain Python variable resets when Streamlit reruns the script, "
    "but st.session_state preserves its value across reruns."
)
