import streamlit as st
from database.db import get_species

def render():
    st.header("Species Handbook")
    df = get_species()
    q = st.text_input("Search common name, scientific name, family, diet, or habitat")
    if q:
        mask = df.astype(str).apply(lambda col: col.str.contains(q, case=False, na=False)).any(axis=1)
        df = df[mask]
    if df.empty:
        st.warning("No matching profiles. Add a verified species record in the database CSV.")
        return
    names = df["common_name"].tolist()
    selected = st.selectbox("Select a species", names)
    row = df[df.common_name == selected].iloc[0]
    st.subheader(row.common_name)
    st.markdown(f"*{row.scientific_name}*")
    a,b,c = st.columns(3)
    a.metric("Suborder", row.suborder or "Not entered")
    b.metric("Maximum length (m)", row.max_length_m if row.max_length_m != "" else "—")
    c.metric("Maximum mass (kg)", row.max_mass_kg if row.max_mass_kg != "" else "—")
    for label, field in [("Classification", ["family", "genus"]), ("Diet & feeding", ["diet", "feeding_strategy"]),
                         ("Habitat & distribution", ["habitat", "distribution"]), ("Behaviour", ["social_behavior"]),
                         ("Conservation", ["conservation_status", "population_trend"]), ("Natural history notes", ["notes"]),
                         ("Sources", ["source"])]:
        with st.expander(label, expanded=label in ["Classification", "Diet & feeding"]):
            for f in field:
                value = row[f]
                if value and str(value).strip():
                    st.write(f"**{f.replace('_',' ').title()}:** {value}")
    st.caption("Measurements are maxima/estimates, not typical values. Verify status and population-specific data against cited current assessments.")
