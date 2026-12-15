import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Recipe Collection",
    page_icon="🍽️",
    layout="wide"
)

st.title("🍽️ Recipe Collection")
st.write("Your personal collection of delicious recipes!")

if "recipes" not in st.session_state:
    st.session_state.recipes = []
