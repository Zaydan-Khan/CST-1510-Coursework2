
"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run: streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd


# --- 1. Original DataFrame --------------------------------------------

df = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})


# --- 2. st.dataframe - interactive, sortable, scrollable ---------------

st.dataframe(df)


# --- 3. st.table - static, simpler, no sorting -------------------------

st.table(df.head(2))


# --- 4. st.metric - a big headline number ------------------------------

st.metric("Devices online", 11, delta=-1)


# --- 5. Status messages - colour-coded, instantly readable --------------

st.success("All systems normal")
st.warning("1 device needs attention")
st.error("Firewall unreachable")


# --- 6. YOUR TURN: Build your own DataFrame -----------------------------

my_df = pd.DataFrame({
    "name": ["Laptop-1", "Server-1", "Printer-1", "Router-2"],
    "open_issues": [0, 4, 2, 0],
    "status": ["OK", "WARNING", "WARNING", "OK"],
})

st.subheader("My DataFrame")
st.dataframe(my_df)


# --- 7. Show a metric for the number of flagged rows -------------------

flagged_count = len(my_df[my_df["open_issues"] > 0])

st.metric("Flagged devices", flagged_count)


# --- 8. Choose the correct status message -------------------------------

if flagged_count == 0:
    st.success("All systems normal")
else:
    st.warning(f"{flagged_count} device(s) need attention")


# --- TRY IT COMPLETED ---------------------------------------------------
