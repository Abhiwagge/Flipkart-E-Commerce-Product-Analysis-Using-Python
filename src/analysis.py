"""Flipkart E-Commerce Product Analysis

Analysis pipeline.

Scaffold generated from the Master Resume by the local Job Agent. Run it against your own copy of the dataset to reproduce the charts.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

products = pd.read_csv('data/products.csv')

# 1. Standardise the inconsistent fields
products['price'] = (products['price']
                       .astype(str)
                       .str.replace('[^0-9.]', '', regex=True)
                       .astype(float))
products['rating'] = pd.to_numeric(products['rating'], errors='coerce')

# 2. Clean and normalise
products = products.dropna(subset=['price', 'rating'])
products['category'] = products['category'].str.strip().str.title()

print(products.groupby('category')['price']
      .agg(['min', 'mean', 'max']).sort_values('mean', ascending=False))

sns.histplot(data=products, x='price', hue='category', multiple='stack')
plt.title('Price distribution by category')
plt.savefig('assets/price_distribution.png', dpi=150)
