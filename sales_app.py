# TASK 1
import streamlit as st
import pandas as pd


st.title(" Sales Summary Dashboard")
st.subheader("Filter sales data by category and visualize trends")

data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Tablet", "Jacket"],
    "Category": ["Electronics", "Clothing", "Electronics", "Footwear", "Electronics", "Clothing"],
    "Sales": [50000, 15000, 30000, 20000, 25000, 18000]
}

df = pd.DataFrame(data)

# TASK 2

st.sidebar.header("🔍 Filter Options")

categories = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select Category", categories)


filtered_df = df[df["Category"] == selected_category]


st.write(f"### Showing data for: {selected_category}")
st.dataframe(filtered_df)

st.write("### Sales Trend")
st.line_chart(filtered_df.set_index("Product")["Sales"])