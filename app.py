# ==========================================
# 🌐 SALES WEB DASHBOARD (WITH FILTERS)
# ==========================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Sales Dashboard", layout="wide")

# ------------------------------------------
# 📥 Load Data
# ------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv(r"C:\project\sales_data_converted.csv")
    df = df.dropna()

    df["Quantity Ordered"] = pd.to_numeric(df["Quantity Ordered"], errors="coerce")
    df["Price Each"] = pd.to_numeric(df["Price Each"], errors="coerce")
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["Month"] = df["Order Date"].dt.month_name()

    return df

df = load_data()

# ------------------------------------------
# 🎯 Sidebar Filters
# ------------------------------------------
st.sidebar.header("🔍 Filter Data")

# Month filter
month_list = sorted(df["Month"].dropna().unique())
selected_month = st.sidebar.multiselect(
    "Select Month",
    month_list,
    default=month_list
)

# City filter
city_list = sorted(df["City"].dropna().unique())
selected_city = st.sidebar.multiselect(
    "Select City",
    city_list,
    default=city_list
)

# Product filter
product_list = sorted(df["Product"].dropna().unique())
selected_product = st.sidebar.multiselect(
    "Select Product",
    product_list,
    default=product_list
)

# ------------------------------------------
# 📊 Apply Filters
# ------------------------------------------
filtered_df = df[
    (df["Month"].isin(selected_month)) &
    (df["City"].isin(selected_city)) &
    (df["Product"].isin(selected_product))
]

# ------------------------------------------
# 🏆 Title
# ------------------------------------------
st.title("🚀 Advanced Sales Dashboard (Filtered)")

# ------------------------------------------
# 📊 KPIs
# ------------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Revenue", f"{filtered_df['Sales'].sum():,.0f}")
col2.metric("📦 Orders", filtered_df["Order ID"].nunique())
col3.metric("📊 Avg Order", f"{filtered_df['Sales'].mean():.2f}")

best_product = (
    filtered_df.groupby("Product")["Sales"].sum().idxmax()
    if len(filtered_df) > 0 else "N/A"
)
col4.metric("🏆 Best Product", best_product)

st.divider()

# ------------------------------------------
# 📈 Charts
# ------------------------------------------
sns.set_style("whitegrid")

col1, col2 = st.columns(2)

# Top Products
with col1:
    st.subheader("Top Products by Sales")
    fig1, ax1 = plt.subplots()
    sales_product = (
        filtered_df.groupby("Product")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    sales_product.plot(kind="bar", ax=ax1)
    plt.xticks(rotation=45)
    st.pyplot(fig1)

# Monthly Trend
with col2:
    st.subheader("Monthly Sales Trend")
    fig2, ax2 = plt.subplots()
    monthly_sales = filtered_df.groupby("Month")["Sales"].sum()
    monthly_sales.plot(kind="line", marker="o", ax=ax2)
    st.pyplot(fig2)

st.divider()

col3, col4 = st.columns(2)

# Quantity Distribution
with col3:
    st.subheader("Quantity Distribution")
    fig3, ax3 = plt.subplots()
    sns.histplot(filtered_df["Quantity Ordered"], bins=20, kde=True, ax=ax3)
    st.pyplot(fig3)

# Price vs Quantity
with col4:
    st.subheader("Price vs Quantity")
    fig4, ax4 = plt.subplots()
    sns.scatterplot(
        x="Price Each",
        y="Quantity Ordered",
        data=filtered_df,
        ax=ax4
    )
    st.pyplot(fig4)

st.success("✅ Filters Working Successfully!")