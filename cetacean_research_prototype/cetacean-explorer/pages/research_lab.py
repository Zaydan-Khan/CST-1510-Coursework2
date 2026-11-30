import streamlit as st
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from database.db import get_species

def render():
    st.header("Computational Research Lab")
    st.write("Explore basic trait patterns using the current database. This is a learning/demo analysis, not a biological conclusion.")
    df = get_species()
    numeric = df.copy()
    for col in ["max_length_m", "max_mass_kg"]:
        numeric[col] = pd.to_numeric(numeric[col], errors="coerce")
    traits = numeric.dropna(subset=["max_length_m", "max_mass_kg"])
    if len(traits) < 3:
        st.info("Add at least three species with both maximum length and mass to try clustering.")
        return
    n = st.slider("Number of exploratory clusters", 2, min(5, len(traits)), 2)
    X = traits[["max_length_m", "max_mass_kg"]]
    X_scaled = StandardScaler().fit_transform(X)
    model = KMeans(n_clusters=n, random_state=42, n_init=10)
    traits["cluster"] = model.fit_predict(X_scaled).astype(str)
    st.dataframe(traits[["common_name", "max_length_m", "max_mass_kg", "cluster"]], use_container_width=True, hide_index=True)
    st.warning("Clusters depend on the small starter sample and chosen traits. They do not represent validated taxonomic or ecological groups.")
