import streamlit as st
from database.db import init_db, get_species

st.set_page_config(page_title="Cetacean Explorer", page_icon="🐋", layout="wide")
init_db()

st.sidebar.title("🐋 Cetacean Explorer")
page = st.sidebar.radio("Navigate", [
    "Home", "Species Handbook", "Taxonomy", "Evolution", "Ecology",
    "Identification", "Geographic Explorer", "Comparative Lab",
    "Research Lab", "Conservation"
])

st.title("Cetacean Biodiversity & Evolution Explorer")
st.caption("A personal scientific reference and computational research workspace")

if page == "Home":
    species = get_species()
    c1, c2, c3 = st.columns(3)
    c1.metric("Species profiles in starter database", len(species))
    c2.metric("Major cetacean groups", 2)
    c3.metric("Research modules", 8)
    st.markdown("### Explore the cetaceans")
    st.write("Search species, compare biological traits, explore classification, and keep expanding your reference database.")
    st.info("This starter dataset contains a small, curated sample—not the complete living-species checklist. Add verified profiles as you build.")
    st.markdown("**Getting started:** choose *Species Handbook* in the sidebar, then try searching for a common or scientific name.")
elif page == "Species Handbook":
    from pages.species_handbook import render
    render()
elif page == "Taxonomy":
    from pages.taxonomy import render
    render()
elif page == "Evolution":
    from pages.evolution import render
    render()
elif page == "Ecology":
    from pages.ecology import render
    render()
elif page == "Identification":
    from pages.identification import render
    render()
elif page == "Geographic Explorer":
    from pages.geographic_explorer import render
    render()
elif page == "Comparative Lab":
    from pages.comparative_lab import render
    render()
elif page == "Research Lab":
    from pages.research_lab import render
    render()
elif page == "Conservation":
    from pages.conservation import render
    render()
