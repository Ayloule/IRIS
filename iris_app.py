import streamlit as st
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt


# 1. Load the Iris dataset
# Seaborn has the Iris dataset built-in, so we can load it directly.
iris = sns.load_dataset("iris")

# 2. Sidebar filters
st.sidebar.header("Filters")

# Multiselect for species
species_options = iris['species'].unique()  # ['setosa', 'versicolor', 'virginica']
selected_species = st.sidebar.multiselect(
    "Select species:",
    options=species_options,
    default=species_options  # by default, show all
)

# Slider for sepal length range
min_sepal, max_sepal = iris['sepal_length'].min(), iris['sepal_length'].max()
sepal_range = st.sidebar.slider(
    "Select sepal length range:",
    min_value=float(min_sepal),
    max_value=float(max_sepal),
    value=(float(min_sepal), float(max_sepal))
)


# 3. Filter the data
filtered_data = iris[
    (iris['species'].isin(selected_species)) &
    (iris['sepal_length'] >= sepal_range[0]) &
    (iris['sepal_length'] <= sepal_range[1])
]

# 4. Display the filtered data
st.title("EXERCICE 3")
st.header("Interactive Iris Dataset Explorer")

st.subheader("Filtered Data Table")
st.dataframe(filtered_data) # shows the table interactively


# 5. Scatter plot
st.subheader("Sepal Length vs Sepal Width")
fig, ax = plt.subplots()
sns.scatterplot(
    data=filtered_data,
    x="sepal_length",
    y="sepal_width",
    hue="species",
    palette="Set1",
    ax=ax
)
st.pyplot(fig)
