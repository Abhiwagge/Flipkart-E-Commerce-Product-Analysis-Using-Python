# 🛍️ Flipkart E-Commerce Product Analysis – Python

> Product pricing, discount, and rating analysis using the OSEMN data science framework

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://python.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)](https://jupyter.org)

## 📌 Project Overview

Applied the **OSEMN framework** (Obtain → Scrub → Explore → Model → iNterpret) to Flipkart's product dataset to identify pricing strategies, discount patterns, and customer rating drivers.

## 🔍 Key Insights

| Question | Answer |
|---|---|
| 💰 Highest discounts | Clothing & Mobile accessories (avg 40–60%) |
| ⭐ Best rated category | Books (avg 4.3/5) |
| 📉 Price vs Rating | Weak positive correlation (r = 0.21) |
| 🏷️ Top brand by volume | Samsung, Nike, Puma |

## 📐 OSEMN Steps

| Step | Action |
|---|---|
| **O**btain | Load Flipkart CSV dataset |
| **S**crub | Handle nulls, fix dtypes, remove outliers |
| **E**xplore | 10+ visualisations, correlation matrix |
| **M**odel | Linear regression — price predictors |
| **i**Nterpret | Business recommendations |

## 🗂️ Structure

```
├── Flipkart_Analysis.ipynb         # Main notebook
├── data/
│   └── flipkart_products.csv       # Product dataset
└── charts/                         # Exported plots
```

## 🛠️ Tech Stack
`Python` · `Pandas` · `NumPy` · `Matplotlib` · `Seaborn` · `Scikit-learn` · `Jupyter`

## 👤 Author
**Abhishek Wagge** — [LinkedIn](https://linkedin.com/in/abhiwagge) · [Portfolio](https://abhiwagge.com)
