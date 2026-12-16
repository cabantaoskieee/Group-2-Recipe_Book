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
    
# sidebar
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
    
    add_button = st.form_submit_button("Save Recipe")
    if add_button:
        if name.strip() and ingredients.strip() and instructions.strip():
            new_recipe = {
                "name": name.strip(),
                "category": category,
                "prep_time": prep_time,
                "ingredients": ingredients.strip(),
                "instructions": instructions.strip()
            }
            
            st.session_state.recipes.append(new_recipe)
            st.success("Recipe saved!")
            st.snow()
            
        else:
            st.error("Please complete all fields.")
            
# access recipe easier 
recipes = st.session_state.recipes

# navi
tab1, tab2 = st.tabs(["📖 Recipe Collection", "📊 Dashboard"])

# search and display tab
with tab1:
    # search
    st.header("My Recipes")
    search = st.text_input(
        "Search Recipe 🔎",
        placeholder="Type a recipe name..."
    )

    filtered_recipes = []

    for recipe in recipes:
        if search.lower() in recipe["name"].lower():
            filtered_recipes.append(recipe)
            
    # for display
    if filtered_recipes:
        for recipe in filtered_recipes:
            with st.container(border=True):
                st.subheader("🍴 " + recipe["name"])
                
                col1, col2 = st.columns(2)
                col1.write("**Category:** " + recipe["category"])
                col2.write(
                    "**Preparation Time:** "
                    + str(recipe["prep_time"]) + " minutes"
                )

                with st.expander("View Recipe Details"):

                    st.write("Ingredients")
                    st.write(recipe["ingredients"])
                    st.write("Instructions")
                    st.write(recipe["instructions"])
                    
    else:
        if search:
            st.warning("No recipe found.")
        else:
            st.info("Your recipe collection is empty.")

# dashboard tab
with tab2:
    st.header(" 📊Recipe Dashboard")
    total_recipes = len(recipes)
    category_list = []
    total_time = 0
    
    for recipe in recipes:
        if recipe["category"] not in category_list:
            category_list.append(recipe["category"])
        total_time += recipe["prep_time"]
    
    total_categories = len(category_list)
    
    if total_recipes > 0:
        average_time = total_time / total_recipes
    else:
        average_time = 0  
        
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Recipes", total_recipes)
    col2.metric("Categories", total_categories)
    col3.metric(
        "Average Preparation Time",
        str(round(average_time, 1)) + " min"
    )

st.divider()
    
st.subheader("📈 Recipes by Category")
if recipes:
        category_counts = {}
        for recipe in recipes:
            category = recipe["category"]
            if category in category_counts:
                category_counts[category] += 1
            else:
                category_counts[category] = 1

        chart_data = pd.DataFrame(
            list(category_counts.items()),
            columns=["Category", "Recipe Count"]
        )

        chart_data = chart_data.set_index("Category")
        st.bar_chart(chart_data)
else:
        st.info("Add recipes to see your chart.")
        
st.divider()
st.caption("Recipe Book | Streamlit Finale Project | Goup_2 | IT5_1947")
