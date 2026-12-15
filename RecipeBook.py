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

st.sidebar.title("➕ Add New Recipe")

with st.sidebar.form("add_recipe"):
    name = st.text_input("Recipe Name")
    category = st.selectbox(
        "Category",
        ["Breakfast", "Lunch", "Dinner",
         "Dessert", "Snacks", "Drinks", "Other"]
    )

    prep_time = st.number_input(
        "Preparation Time (minutes)",
        min_value=1,
        value=15
    )
    ingredients = st.text_area(
        "Ingredients",
        placeholder="Enter ingredients here..."
    )

    instructions = st.text_area(
        "Instructions",
        placeholder="Enter cooking instructions..."
    )
