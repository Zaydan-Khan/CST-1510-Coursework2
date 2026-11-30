import streamlit as st
from database.db import get_species

def render():
    st.header("Ecology & Natural History")
    df = get_species()
    topic = st.selectbox("Ecological lens", ["Diet", "Feeding strategy", "Habitat", "Social behaviour"])
    field = {"Diet":"diet", "Feeding strategy":"feeding_strategy", "Habitat":"habitat", "Social behaviour":"social_behavior"}[topic]
    for _, r in df.iterrows():
        with st.expander(f"{r.common_name} — {r.scientific_name}"):
            st.write(r[field] if r[field] else "Not yet entered")
    st.caption("Ecological traits can vary by population, season, age class, and ecotype; record that context when adding detailed data.")
