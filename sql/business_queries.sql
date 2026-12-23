-- Run after src/sql_analysis.py creates data/processed/global_superstore.db.
SELECT SUM("Sales") AS total_sales, SUM("Profit") AS total_profit,
       SUM("Profit") / NULLIF(SUM("Sales"),0) * 100 AS profit_margin_pct
FROM transactions;

SELECT "Product ID", "Product Name", SUM("Sales") AS sales, SUM("Profit") AS profit
FROM transactions GROUP BY "Product ID", "Product Name" ORDER BY profit DESC LIMIT 20;

SELECT Year, SUM("Sales") AS sales, SUM("Profit") AS profit,
       COUNT(DISTINCT "Order ID") AS orders
FROM transactions GROUP BY Year ORDER BY Year;

SELECT Category, "Sub-Category", SUM("Sales") AS sales, SUM("Profit") AS profit
FROM transactions GROUP BY Category, "Sub-Category" ORDER BY profit;

SELECT Region, SUM("Sales") AS sales, SUM("Profit") AS profit
FROM transactions GROUP BY Region ORDER BY sales DESC;

SELECT Segment, COUNT(DISTINCT "Customer ID") AS customers, SUM("Sales") AS sales, SUM("Profit") AS profit
FROM transactions GROUP BY Segment ORDER BY sales DESC;

SELECT * FROM transactions WHERE Profit < 0 ORDER BY Profit LIMIT 100;

SELECT "Discount Band", COUNT(*) AS lines, SUM("Sales") AS sales, SUM("Profit") AS profit
FROM transactions GROUP BY "Discount Band" ORDER BY "Discount Band";

SELECT strftime('%Y-%m', "Order Date") AS month, SUM("Sales") AS sales, SUM("Profit") AS profit
FROM transactions GROUP BY month ORDER BY month;
