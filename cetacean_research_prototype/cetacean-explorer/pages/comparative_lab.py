import streamlit as st
import plotly.express as px
from database.db import get_species

def render():
    st.header("Comparative Biology Lab")
    df = get_species()
    names = df.common_name.tolist()
    if len(names) < 2:
        st.info("Add at least two species to compare.")
        return
    left = st.selectbox("Species A", names, index=0)
    right = st.selectbox("Species B", names, index=min(1, len(names)-1))
    a = df[df.common_name == left].iloc[0]
    b = df[df.common_name == right].iloc[0]
    for field, label in [("scientific_name","Scientific name"),("suborder","Suborder"),("family","Family"),("diet","Diet"),("feeding_strategy","Feeding strategy"),("habitat","Habitat"),("conservation_status","Conservation status")]:
        c1,c2 = st.columns(2)
        c1.markdown(f"**{label}**\n\n{a[field] or 'Not entered'}")
        c2.markdown(f"**{label}**\n\n{b[field] or 'Not entered'}")
    numeric = df.copy()
    numeric["max_length_m"] = numeric["max_length_m"].replace("", float("nan")).astype(float)
    plot = numeric.dropna(subset=["max_length_m"])
    if not plot.empty:
        st.plotly_chart(px.bar(plot, x="common_name", y="max_length_m", title="Maximum reported length (m)"), use_container_width=True)
    st.caption("Maximum values are not directly comparable without checking measurement definitions, sex, population, and source.")
