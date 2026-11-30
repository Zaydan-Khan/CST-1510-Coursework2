import streamlit as st
from database.db import get_species

def render():
    st.header("Conservation Database")
    df = get_species()
    st.write("Conservation labels in this starter dataset are placeholders for a sourced, dated assessment workflow. Verify the latest assessment before using them in coursework or research.")
    st.dataframe(df[["common_name", "scientific_name", "conservation_status", "population_trend", "source"]], use_container_width=True, hide_index=True)
    st.markdown("### Threats to record")
    st.write("Bycatch and entanglement · vessel strikes · underwater noise · prey depletion · habitat change · pollution · climate change")
