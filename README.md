# Customer Segmentation using Unsupervised Learning

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Clustering-orange?logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![UMAP](https://img.shields.io/badge/UMAP-Visualization-green)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Project Overview

Segmenting **16,978 customers** into actionable groups based on spending behavior, demographics, and engagement patterns using **K-Means++ clustering**. The project follows a full data science pipeline — from exploratory analysis and feature engineering to model selection and business interpretation — identifying **4 distinct customer segments** that enable targeted marketing strategies.

> **Academic Context:** Data Mining I, Master's in Data Science & Advanced Analytics — Nova IMS (2025/2026)

---

## Key Results

The analysis identified **4 customer segments** with distinct behavioral and spending profiles:

| Cluster | Segment | Key Characteristics |
|:-------:|---------|-------------------|
| **0** | Balanced Loyal Customers | Diversified spending across categories, long tenure, consistent engagement |
| **1** | Promotion-Driven Explorers | High sensitivity to promotions, moderate spend, high product diversity |
| **2** | Low-Engagement Essentials | Minimal spending and engagement, fewer store visits, low product diversity |
| **3** | High-Value Family Customers | Highest lifetime spend, larger households, premium product preferences |

Each cluster was profiled across spending patterns (groceries, meat, fish, electronics, etc.), behavioral metrics (store visits, complaints, promotion usage), demographics (age, gender, household composition), and customer loyalty indicators.

---

## Methodology

```
Raw Data (16,978 customers, 25 features)
    │
    ▼
Exploratory Data Analysis ──── ydata-profiling reports, distributions, correlations
    │
    ▼
Data Preparation ──── Feature engineering, missing value imputation, incoherence detection
    │
    ▼
Outlier Treatment ──── Log transformation (spending), Winsorization (behavioral features)
    │
    ▼
Feature Scaling ──── RobustScaler (outlier-resistant normalization)
    │
    ▼
Clustering ──── K-Means++ (k=4), validated via Elbow method + Silhouette analysis
    │
    ▼
Business Analysis ──── Cluster profiling, UMAP visualization, strategic recommendations
```

---

## Approaches Explored

We evaluated multiple approaches before selecting the final model:

| Approach | Outcome |
|----------|---------|
| **K-Means++ (k=2 to k=10)** | Elbow method showed diminishing returns after k=4 |
| **Silhouette Analysis** | k=3 scored slightly higher, but k=4 provided more interpretable and actionable segments |
| **HDBSCAN** | Considered but discarded — K-Means achieved better cluster separation; data showed no hierarchical structure and had sufficient separation in feature space |
| **PCA** | Discarded after analysis confirmed dimensionality reduction was insufficient to justify its use |
| **UMAP** | Used for 2D visualization of clusters (not for feature reduction in clustering) |

> For a detailed breakdown of all methodological decisions, see [`exploration/EXPLORATION.md`](exploration/EXPLORATION.md)

---

## Skills Demonstrated

- **Exploratory Data Analysis** — Automated profiling, distribution analysis, correlation matrices
- **Feature Engineering** — Temporal features (age, tenure), semantic aggregation of spending categories, boolean encoding
- **Data Preprocessing** — KNN imputation, incoherence detection, log transforms, winsorization
- **Unsupervised Learning** — K-Means++ clustering with rigorous model selection (Elbow + Silhouette)
- **Dimensionality Reduction** — UMAP projections for cluster visualization
- **Business Interpretation** — Translating cluster profiles into actionable marketing strategies

---

## Dataset

| Property | Details |
|----------|---------|
| **Records** | 16,978 customers |
| **Features** | 25 columns |
| **Categories** | Demographics, household composition, spending by product category (10 categories), engagement metrics, customer history, geographic info |

Key feature groups:
- **Spending**: groceries, electronics, vegetables, drinks, meat, fish, hygiene, videogames, pet food
- **Behavior**: complaints, store visits, typical hour, promotion sensitivity, product diversity
- **Demographics**: gender, age (derived from birthdate), kids/teens at home
- **History**: years as customer (derived from first transaction year)

---

## Tech Stack

| Category | Tools |
|----------|-------|
| **Language** | Python 3 |
| **Data** | Pandas, NumPy, SQLite3 |
| **ML** | scikit-learn (KMeans, PCA, KNNImputer, RobustScaler, Silhouette Score) |
| **Visualization** | Matplotlib, Seaborn, UMAP |
| **Profiling** | ydata-profiling |

---

## How to Run

```bash
# Clone the repository
git clone https://github.com/diogovasconcelosmerca/customer-segmentation.git
cd customer-segmentation

# Install dependencies
pip install -r requirements.txt

# Open the notebook
jupyter notebook notebook/customer_segmentation.ipynb
```

---

## Project Structure

```
customer-segmentation/
├── README.md
├── requirements.txt
├── notebook/
│   └── customer_segmentation.ipynb    # Full analysis notebook
├── exploration/
│   └── EXPLORATION.md                 # Methodology decisions & approaches explored
├── report/
│   └── DM1_Group21_Report.pdf         # Full academic report
├── data/
│   └── customer_info.csv              # Customer dataset (16,978 records)
└── assets/                            # Visualizations and figures
```

---

## Report

The full academic report (PDF) with detailed methodology, results, and business recommendations is available at [`report/DM1_Group21_Report.pdf`](report/DM1_Group21_Report.pdf).

---

## Authors

**Group 21** — Data Mining I, Master's in Data Science & Advanced Analytics  
Nova IMS — Universidade Nova de Lisboa (2025/2026)

- [Diogo Vasconcelos](https://github.com/diogovasconcelosmerca)
- [Madalina Noje](https://github.com/madalinanoje)
