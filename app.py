import streamlit as st
import psycopg2
import pandas as pd
import matplotlib.pyplot as plt

# 🔹 Connect to RDS
conn = psycopg2.connect(
    host="sales-db.cgtkuwimyxb9.us-east-1.rds.amazonaws.com",
    database="sales_db",
    user="postgres",
    password="postgres123"
)

# 🔹 Load data
query = "SELECT * FROM sales"
df = pd.read_sql(query, conn)

# 🔹 Title
st.title("📊 Sales Dashboard")

# 🔹 Total Revenue
total_revenue = df["total_price"].sum()
st.metric("💰 Total Revenue", f"${total_revenue}")

# 🔹 Revenue by Category
st.subheader("Revenue by Category")

category_data = df.groupby("category")["total_price"].sum()

fig, ax = plt.subplots()
category_data.plot(kind="bar", ax=ax)
st.pyplot(fig)

# 🔹 Top Customers
st.subheader("Top Customers")

top_customers = df.groupby("customer")["total_price"].sum().sort_values(ascending=False)
st.dataframe(top_customers)

# 🔹 Full Data
st.subheader("All Sales Data")
st.dataframe(df)
