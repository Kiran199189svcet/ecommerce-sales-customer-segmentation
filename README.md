# E-Commerce Sales & Customer Segmentation Analysis

A portfolio project demonstrating SQL analysis, Python (Pandas), and an interactive Streamlit dashboard using a **synthetic, reproducible e-commerce dataset**.

> **Data note:** The CSV files in `data/` are synthetic and were generated for learning and portfolio demonstration. They do not represent a real company or actual customer transactions.

## Business questions
1. What are total sales, order count, and average order value?
2. Which product categories and cities contribute most to revenue?
3. How do sales change month over month?
4. Which customers are high-value, loyal, or at risk based on RFM analysis?

## Tools
- SQL (joins, aggregations, CTEs, window functions)
- Python (Pandas, NumPy, Matplotlib)
- Streamlit (interactive dashboard)
- Power BI (optional extension; DAX measures and build guide are provided)

## Repository structure
```text
data/       Synthetic customers, products, orders, and order items
sql/        SQL schema and business analysis queries
src/        Python data preparation and RFM analysis
power_bi/   Optional Power BI data model, DAX measures, and build guide
```

## How to run the Python analysis
```bash
pip install -r requirements.txt
python src/analyze_sales.py
```
The script writes `outputs/monthly_sales.csv` and `outputs/customer_rfm.csv`.

## SQL workflow
Run `sql/schema.sql` first in SQLite, then run the queries in `sql/analysis_queries.sql`.
The SQL uses SQLite-compatible syntax.

## Optional Power BI extension guide
Import the four CSV files. Create relationships:
- `customers[customer_id]` 1:* `orders[customer_id]`
- `orders[order_id]` 1:* `order_items[order_id]`
- `products[product_id]` 1:* `order_items[product_id]`

Create a calculated column in `order_items`:
```DAX
Line Revenue = order_items[quantity] * order_items[unit_price] * (1 - order_items[discount])
```
Suggested measures are in `power_bi/measures.dax`.

Suggested visuals:
- KPI cards: Total Revenue, Total Orders, Average Order Value
- Line chart: Monthly Revenue
- Bar chart: Revenue by Category
- Bar chart: Revenue by City
- Table: Customer RFM segments
- Slicers: Date, City, Category, Order Status

## Important assumptions
- Revenue is calculated from order items for orders with status `Delivered`.
- RFM uses the latest order date in the dataset as the analysis reference date.
- The RFM thresholds are percentile-based and intended for demonstration.

## Portfolio integrity
This project is a learning/portfolio exercise built with synthetic data. The interactive Streamlit dashboard is deployed and linked above. The `power_bi/` folder contains an optional guide and DAX measures for extending the project in Power BI; a Power BI `.pbix` report is not included.


## Live interactive dashboard (Streamlit)

**[Open the live E-Commerce Sales & Customer Analytics dashboard](https://ecommerce-sales-customer-segmentation-3jdgicbrkazpprwesqxpvt.streamlit.app/)**

A ready-to-run interactive dashboard is included in `app.py`. It provides filters for city, category, order status and date, plus sales KPIs, monthly trend, category/city/product performance, order-status mix and a customer sales table.

### Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard reads the CSV files in `data/`. All records are synthetic and intended for portfolio demonstration. Net sales are calculated from line items after discount; sales performance charts and KPIs use Delivered orders only.


## Project highlights

- Built SQL queries to analyze revenue, customer behavior, product performance, order status, and month-over-month trends.
- Used Python and Pandas to prepare sales data and perform customer RFM analysis.
- Developed and deployed an interactive Streamlit dashboard with filters and business KPIs.
- Documented findings and practical recommendations in `business_insights.md`.

## Suggested interview talking points

1. **Business problem:** Understand sales performance, product demand, and customer purchasing behavior.
2. **Tools used:** SQL for querying, Python/Pandas for analysis, and Streamlit for interactive visualization.
3. **Key learning:** Compare delivered sales with order-status patterns and identify high-value and repeat customers.
4. **Limitation:** The dataset is synthetic and small, so findings demonstrate analytical workflow rather than real-world business performance.
