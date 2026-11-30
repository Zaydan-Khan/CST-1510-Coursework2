import streamlit as st
import pandas as pd
import plotly.express as px

def render():
    st.header("Evolution & Phylogeny")
    st.write("Cetaceans are even-toed ungulates (Cetartiodactyla); living cetaceans are commonly divided into Mysticeti and Odontoceti.")
    tree = {"name":"Cetacea", "children":[
        {"name":"Mysticeti (baleen whales)", "children":[{"name":"Balaenopteridae"},{"name":"Balaenidae"},{"name":"Eschrichtiidae"},{"name":"Neobalaenidae"}]},
        {"name":"Odontoceti (toothed whales)", "children":[{"name":"Delphinidae"},{"name":"Phocoenidae"},{"name":"Physeteridae"},{"name":"Ziphiidae"},{"name":"Monodontidae"}]}
    ]}
    st.json(tree, expanded=True)
    st.warning("This is a simplified overview, not a data-derived or time-scaled phylogenetic tree. Later, load a published tree with its citation and taxon coverage.")
