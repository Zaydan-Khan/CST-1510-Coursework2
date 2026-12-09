import streamlit as st

st.title("Ops Console")
st.write("This app monitors real repository data.")

st.title("Widgets - text_imput, Button, slider usage")
name = st.text_input("Your name: ")

if st.button("Scan Now"):
    st.write("Scanning")

st.slider("Slider", 10, 65, 10, 20)
st.write(st.slider)

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1
st.write(st.session_state.count)
st.write("Total: ", st.session_state.count)

if "score" not in st.session_state:
    st.session_state = 0

if st.button("Add 5 points"):
    st.session_state.score += 5

if st.button("reset"):
    st.session_state.score = 0

st.write("Score: ", st.session_state.score)

agree = st.checkbox("Agree to T&C")

if agree:
    st.write("You have accepted the terms and conditions")
else:
    st.write("You have to accept the terms and conditions")
