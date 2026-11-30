-- Flipkart E-Commerce Product Analysis
-- SQL version of the analysis in src/analysis.py
-- Scaffold generated from the Master Resume by the local Job Agent. Run it against your own copy of the dataset to reproduce the charts.

-- 1. Price distribution per category
SELECT category,
       MIN(price)  AS min_price,
       AVG(price)  AS avg_price,
       MAX(price)  AS max_price
FROM   products
GROUP  BY category
ORDER  BY avg_price DESC;

-- 2. Discount concentration
SELECT category,
       ROUND(AVG(discount), 2) AS avg_discount,
       COUNT(*)                 AS products
FROM   products
GROUP  BY category
ORDER  BY avg_discount DESC;
