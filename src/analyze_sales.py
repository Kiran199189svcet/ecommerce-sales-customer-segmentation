from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

customers = pd.read_csv(DATA / "customers.csv")
products = pd.read_csv(DATA / "products.csv")
orders = pd.read_csv(DATA / "orders.csv", parse_dates=["order_date"])
items = pd.read_csv(DATA / "order_items.csv")

sales = (orders.query("order_status == 'Delivered'")
         .merge(items, on="order_id")
         .merge(products[["product_id", "product_name", "category"]], on="product_id")
         .merge(customers[["customer_id", "city"]], on="customer_id"))
sales["line_revenue"] = sales["quantity"] * sales["unit_price"] * (1 - sales["discount"])

monthly = (sales.assign(month=sales["order_date"].dt.to_period("M").astype(str))
           .groupby("month", as_index=False)["line_revenue"].sum()
           .rename(columns={"line_revenue": "monthly_revenue"}))
monthly.to_csv(OUT / "monthly_sales.csv", index=False)

reference_date = orders["order_date"].max() + pd.Timedelta(days=1)
rfm = (sales.groupby("customer_id")
       .agg(recency=("order_date", lambda x: (reference_date - x.max()).days),
            frequency=("order_id", "nunique"),
            monetary=("line_revenue", "sum"))
       .reset_index())

rfm["R_score"] = pd.qcut(rfm["recency"].rank(method="first"), 5, labels=[5,4,3,2,1]).astype(int)
rfm["F_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)
rfm["M_score"] = pd.qcut(rfm["monetary"].rank(method="first"), 5, labels=[1,2,3,4,5]).astype(int)

def segment(row):
    if row.R_score >= 4 and row.F_score >= 4 and row.M_score >= 4:
        return "Champions"
    if row.R_score >= 3 and row.F_score >= 3:
        return "Loyal Customers"
    if row.R_score <= 2:
        return "At Risk"
    return "Potential Loyalists"

rfm["segment"] = rfm.apply(segment, axis=1)
rfm.to_csv(OUT / "customer_rfm.csv", index=False)

print("Analysis complete.")
print(f"Delivered revenue: {sales['line_revenue'].sum():,.2f}")
print(f"Unique customers with delivered purchases: {sales['customer_id'].nunique()}")
print(f"Outputs saved to: {OUT}")
