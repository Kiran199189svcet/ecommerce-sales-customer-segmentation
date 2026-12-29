import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="E-Commerce Analytics", page_icon="🛍️", layout="wide")
st.title("E-Commerce Sales & Customer Analytics")
st.caption("Interactive portfolio dashboard | Synthetic demonstration dataset")

BASE = Path(__file__).parent
DATA = BASE / "data"

@st.cache_data
def load_data():
    customers = pd.read_csv(DATA / "customers.csv")
    products = pd.read_csv(DATA / "products.csv")
    orders = pd.read_csv(DATA / "orders.csv", parse_dates=["order_date"])
    items = pd.read_csv(DATA / "order_items.csv")
    df = (items.merge(orders, on="order_id", how="left")
          .merge(products, on="product_id", how="left")
          .merge(customers, on="customer_id", how="left"))
    df["gross_sales"] = df["quantity"] * df["unit_price"]
    df["revenue"] = df["gross_sales"] * (1 - df["discount"])
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return customers, orders, df

customers, orders, sales = load_data()
st.sidebar.header("Dashboard filters")
cities = sorted(sales["city"].dropna().unique())
categories = sorted(sales["category"].dropna().unique())
statuses = sorted(sales["status"].dropna().unique())
city_filter = st.sidebar.multiselect("City", cities, default=cities)
category_filter = st.sidebar.multiselect("Category", categories, default=categories)
status_filter = st.sidebar.multiselect("Order status", statuses, default=["Delivered"])
date_min, date_max = sales["order_date"].min().date(), sales["order_date"].max().date()
date_range = st.sidebar.date_input("Order date range", (date_min, date_max), min_value=date_min, max_value=date_max)

filtered = sales[
    sales["city"].isin(city_filter) &
    sales["category"].isin(category_filter) &
    sales["status"].isin(status_filter)
].copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[filtered["order_date"].dt.date.between(date_range[0], date_range[1])]

delivered = filtered[filtered["status"] == "Delivered"]
revenue = delivered["revenue"].sum()
orders_count = delivered["order_id"].nunique()
customers_count = delivered["customer_id"].nunique()
aov = revenue / orders_count if orders_count else 0
c1,c2,c3,c4 = st.columns(4)
c1.metric("Net sales", f"₹{revenue:,.0f}")
c2.metric("Delivered orders", f"{orders_count:,}")
c3.metric("Unique customers", f"{customers_count:,}")
c4.metric("Average order value", f"₹{aov:,.0f}")

st.divider()
left,right = st.columns(2)
monthly = delivered.groupby("month", as_index=False)["revenue"].sum().sort_values("month")
left.subheader("Monthly sales trend")
left.plotly_chart(px.line(monthly, x="month", y="revenue", markers=True,
    labels={"month":"Month","revenue":"Net sales (₹)"}, template="plotly_white"), use_container_width=True)
cat = delivered.groupby("category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=True)
right.subheader("Sales by product category")
right.plotly_chart(px.bar(cat, x="revenue", y="category", orientation="h",
    labels={"category":"Category","revenue":"Net sales (₹)"}, template="plotly_white"), use_container_width=True)

left,right = st.columns(2)
city = delivered.groupby("city", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)
left.subheader("Top cities by sales")
left.plotly_chart(px.bar(city, x="city", y="revenue",
    labels={"city":"City","revenue":"Net sales (₹)"}, template="plotly_white"), use_container_width=True)
product = delivered.groupby("product_name", as_index=False).agg(
    revenue=("revenue","sum"), units=("quantity","sum")).sort_values("revenue", ascending=False).head(8)
right.subheader("Top 8 products")
right.plotly_chart(px.bar(product, x="revenue", y="product_name", orientation="h",
    hover_data=["units"], labels={"product_name":"Product","revenue":"Net sales (₹)"},
    template="plotly_white").update_layout(yaxis={"categoryorder":"total ascending"}), use_container_width=True)

st.divider()
st.subheader("Order status overview")
status = orders[orders["customer_id"].isin(customers["customer_id"])]["status"].value_counts().rename_axis("status").reset_index(name="orders")
st.plotly_chart(px.pie(status, names="status", values="orders", hole=.55, template="plotly_white"), use_container_width=True)

st.subheader("Customer sales detail")
customer_table = (delivered.groupby(["customer_id","customer_name","city"], as_index=False)
                  .agg(orders=("order_id","nunique"), net_sales=("revenue","sum"))
                  .sort_values("net_sales", ascending=False))
st.dataframe(customer_table, use_container_width=True, hide_index=True)
st.caption("Metric definition: net sales = quantity × unit price × (1 − discount), for Delivered orders only. Dataset is synthetic and intended for portfolio demonstration.")
