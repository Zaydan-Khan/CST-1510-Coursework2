
"""
MORE WIDGETS AND CHARTS
===========================
st.multiselect lets the user pick several options, st.number_input takes a number,
and st.line_chart draws a line.
Run: streamlit run 03_more_widgets_and_charts.py
"""

import pandas as pd
import streamlit as st


# --- 1. Create the DataFrame --------------------------------------------

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})


st.title("Sales")


# --- 2. Multiselect: choose cities --------------------------------------

cities = sorted(df["city"].unique())

chosen = st.multiselect(
    "Cities",
    cities,
    default=cities
)


# --- 3. Number input: minimum sales -------------------------------------

minimum = st.number_input(
    "Minimum sales",
    min_value=0,
    value=0,
    step=1
)


# --- 4. Filter the DataFrame --------------------------------------------

filtered = df[
    df["city"].isin(chosen)
    & (df["sales"] >= minimum)
]


st.metric("Rows shown", len(filtered))


# --- 5. Check for an empty result ---------------------------------------

if filtered.empty:
    st.warning("No rows match these filters.")

else:
    st.line_chart(filtered.set_index("day")["sales"])

    st.dataframe(filtered, hide_index=True)


# --- 6. YOUR TURN: Bar chart of total sales per city --------------------

st.subheader("Total sales per city")

if filtered.empty:
    st.warning("No sales data available for the bar chart.")

else:
    sales_per_city = filtered.groupby("city")["sales"].sum()

    st.bar_chart(sales_per_city)


# --- TRY IT COMPLETED ---------------------------------------------------
