# E-commerce Sales Analysis — Business Insights

## Project overview

This project analyzes a **synthetic e-commerce dataset** using SQL and a Streamlit dashboard. The analysis covers sales performance, customer purchasing behaviour, product performance, and order status.

> The figures below are based on the project dataset. They are illustrative and should not be interpreted as results from a real company.

## Key findings

### 1. Delivered sales performance

- Delivered revenue: **₹367,036.80**
- Delivered orders: **92**
- Average order value (AOV): **₹3,989.53**

**Business interpretation:** The average delivered order is worth approximately ₹3,990. A business could monitor AOV over time and test relevant product bundles or cross-selling offers to see whether customers add more value to each order.

### 2. Order fulfilment

| Order status | Orders | Share |
|---|---:|---:|
| Delivered | 92 | 76.67% |
| Returned | 18 | 15.00% |
| Cancelled | 10 | 8.33% |
| **Total** | **120** | **100%** |

**Business interpretation:** 23.33% of orders were returned or cancelled. The business should investigate return reasons and cancellation patterns, then review product descriptions, delivery experience, and customer feedback to identify possible improvements.

### 3. Customer retention

- **19 of 20 customers** placed more than one order in the dataset.
- Ananya Rao and Dev Malhotra placed **11 orders each**.

**Business interpretation:** Repeat purchasing is common in this small sample. A real business could examine what encourages repeat purchases and use customer segments to plan retention campaigns.

### 4. Customer revenue

The highest-revenue customer in the analysis was **Diya Reddy**, with delivered revenue of **₹53,696.25**.

**Business interpretation:** High-value customers may be suitable for loyalty initiatives, but customer value should be evaluated over a longer period and across a larger dataset before making decisions.

### 5. Product and category performance

The analysis identified **Running Shoes** as the highest-revenue product and **Desk Lamp** as the product with the highest quantity sold (64 units).

**Business interpretation:** Revenue and quantity sold measure different things. The business should track both when planning inventory and promotions.

## Recommended follow-up analyses

1. Compare monthly delivered revenue to identify growth or decline.
2. Track return and cancellation rates by product and category.
3. Segment customers by order frequency and total spending.
4. Compare product revenue with units sold to understand product mix.
5. Monitor AOV and repeat purchase behaviour over time.

## Tools and SQL concepts used

- SQLite and DB Browser for SQLite
- SQL joins, aggregate functions, GROUP BY, HAVING, and subqueries
- Window functions including RANK(), DENSE_RANK(), and LAG()
- Streamlit dashboard for interactive exploration

## Data limitation

The dataset is synthetic and small. The findings are useful for demonstrating SQL analysis and dashboard skills, but they are not statistically representative of a real e-commerce business.
