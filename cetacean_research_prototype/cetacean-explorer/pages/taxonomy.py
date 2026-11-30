import streamlit as st
from database.db import get_species

def render():
    st.header("Taxonomy Explorer")
    df = get_species()
    group = st.selectbox("Browse by", ["suborder", "family", "genus"])
    values = sorted(v for v in df[group].dropna().astype(str).unique() if v)
    selected = st.selectbox(group.title(), values)
    view = df[df[group] == selected][["common_name", "scientific_name", "suborder", "family", "genus"]]
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.info("Taxonomy is a working reference. Keep an authority and version/date alongside a complete checklist when you expand it.")
