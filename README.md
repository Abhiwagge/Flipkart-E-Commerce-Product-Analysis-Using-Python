I could not upload the raw dataset file because its size exceeds GitHub's file upload limit. Instead, I have included the analysis notebook, visualizations, and project documentation. The dataset can be downloaded separately from its original source.
Flipkart E-Commerce Product Analysis Using Python.

Project Overview

This project analyzes Flipkart's e-commerce product dataset to uncover insights related to product pricing, discounts, ratings, brands, and categories. The analysis follows the OSEMN (Obtain, Scrub, Explore, Model, iNterpret) framework and uses Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn for data cleaning, exploration, and visualization.

(1) Business Problem

E-commerce platforms manage thousands of products across multiple categories and brands. Understanding pricing strategies, discount patterns, customer ratings, and category performance can help businesses improve product positioning, optimize discounts, and enhance customer satisfaction.

(2) Objectives

Clean and preprocess raw e-commerce product data.

Analyze product prices and discount patterns.

Evaluate customer ratings and product performance.

Identify top-performing brands and categories.

Generate actionable business insights through data visualization.

(3) Dataset Information

The dataset contains information about Flipkart products, including:

Column	Description

Product_ID	Unique Product Identifier
crawl_timestamp	Data collection date
product_name	Product Name
product_category_tree	Product Category
pid	Product Code
retail_price	Original Product Price
discounted_price	Discounted Selling Price
product_rating	Product Rating
overall_rating	Overall Customer Rating
brand	Product Brand

Methodology (OSEMN Framework)

1. Obtain

Imported the Flipkart dataset using Pandas.

Reviewed dataset dimensions and structure.

Identified available features and data types.


2. Scrub

Removed duplicate records.

Handled missing values.

Converted date columns to appropriate formats.

Converted ratings and price columns into numeric data types.

Created new variables such as:

Discount Amount

Discount Percentage



3. Explore

Performed exploratory data analysis to answer questions such as:

Which brands have the highest number of products?

Which categories dominate the marketplace?

What is the distribution of product prices?

What are the highest-rated products?

Which products receive the largest discounts?


4. Model

Performed correlation analysis between:

Retail Price

Discounted Price

Product Ratings


Explored relationships between pricing and customer ratings.

5. Interpret

Generated business recommendations based on analytical findings.


Key Findings

Most products are rated between 3 and 5 stars.

Discounted prices are strongly associated with retail prices.

A small number of brands account for a significant portion of listed products.

High discounts do not always result in higher customer ratings.

Certain product categories dominate the inventory.

Business Recommendations

Promote highly rated products through targeted marketing campaigns.

Review products with high discounts but low customer ratings.

Focus inventory planning on high-performing categories.

Develop pricing strategies based on category and brand performance.

Improve visibility of products with strong ratings and competitive prices.

Technologies Used

Python

Pandas

NumPy

Matplotlib

Seaborn

Jupyter Notebook

Conclusion

This project demonstrates the application of data cleaning, exploratory data analysis, feature engineering, and visualization techniques to derive meaningful business insights from e-commerce data. The findings can support decision-making related to pricing, promotions, product management, and customer experience.


---

# Flipkart E-Commerce Product Analysis

## How to Run

```bash
pip install -r requirements.txt
# put the dataset in data/
python src/analysis.py
```

The SQL version of the analysis is in `sql/queries.sql`.

## Requirements

- Python 3.9+
- Python, Pandas, NumPy, Matplotlib
- The package list is in `requirements.txt`.

## Screenshots

**retail price**

![retail price](assets/retail_price.png)

**product rating**

![product rating](assets/product_rating.png)

**chart 42**

![chart 42](assets/chart_42.png)

**Correlation Matrix**

![Correlation Matrix](assets/correlation_matrix.png)

**Top 10 Brands**

![Top 10 Brands](assets/top_10_brands.png)

**Top Categories**

![Top Categories](assets/top_categories.png)

**Retail Price Distribution**

![Retail Price Distribution](assets/retail_price_distribution.png)

**Rating Distribution**

![Rating Distribution](assets/rating_distribution.png)

**Price vs Rating**

![Price vs Rating](assets/price_vs_rating.png)

## License

MIT - see `LICENSE`.
