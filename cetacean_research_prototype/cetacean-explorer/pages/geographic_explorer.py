import streamlit as st
from database.db import get_species

def render():
    st.header("Geographic Explorer")
    df = get_species()
    st.write("Distribution summaries for the starter profiles. Map layers will be added when vetted range polygons or occurrence records are imported.")
    q = st.text_input("Filter by region or ocean")
    if q:
        df = df[df.distribution.astype(str).str.contains(q, case=False, na=False)]
    st.dataframe(df[["common_name", "scientific_name", "habitat", "distribution"]], use_container_width=True, hide_index=True)
    st.info("Do not treat broad distribution text as precise range boundaries or evidence of current presence.")
