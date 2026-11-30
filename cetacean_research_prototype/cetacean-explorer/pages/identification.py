import streamlit as st
from database.db import get_species

def render():
    st.header("Species Identification Assistant")
    st.write("Use this as a study aid, not a definitive field identification. Confirm with a regional key and expert guidance.")
    df = get_species()
    sub = st.selectbox("Observed group", ["Any", "Mysticeti", "Odontoceti"])
    length = st.selectbox("Approximate observed size", ["Unknown", "Small (under 4 m)", "Medium (4–10 m)", "Large (over 10 m)"])
    fin = st.selectbox("Visible feature", ["Not sure", "Baleen / no teeth visible", "Teeth visible", "Prominent long tusk"])
    candidates = df.copy()
    if sub != "Any": candidates = candidates[candidates.suborder == sub]
    if length != "Unknown":
        if length.startswith("Small"): candidates = candidates[candidates.max_length_m.astype(float) < 4]
        elif length.startswith("Medium"): candidates = candidates[candidates.max_length_m.astype(float).between(4,10)]
        else: candidates = candidates[candidates.max_length_m.astype(float) > 10]
    if fin == "Baleen / no teeth visible": candidates = candidates[candidates.suborder == "Mysticeti"]
    elif fin == "Teeth visible": candidates = candidates[candidates.suborder == "Odontoceti"]
    elif fin == "Prominent long tusk": candidates = candidates[candidates.common_name.str.contains("Narwhal", case=False)]
    st.subheader("Possible matches in the current starter database")
    st.dataframe(candidates[["common_name", "scientific_name", "family"]], use_container_width=True, hide_index=True)
    st.caption("This simple filter uses maximum reported size and broad traits; it is not a validated dichotomous key.")
