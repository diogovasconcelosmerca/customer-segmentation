# Exploration & Methodology Decisions

This document outlines the reasoning behind every major methodological decision in the project. It shows not just what we chose, but **what we tried, what we discarded, and why**.

---

## 1. Algorithm Selection

### K-Means++ (Final Choice)

K-Means++ was selected as the clustering algorithm after evaluating alternatives. The data exhibited **sufficient separation in the feature space** for centroid-based clustering to produce well-defined segments.

**Why K-Means++ over standard K-Means?**
K-Means++ uses a smarter initialization strategy that spreads initial centroids apart, reducing sensitivity to random initialization and improving convergence stability.

### HDBSCAN (Considered, Discarded)

HDBSCAN was imported and evaluated as a density-based alternative. It was ultimately discarded for the following reasons:

- **K-Means produced better cluster separation** — the clusters were more distinct and interpretable with K-Means
- **No hierarchical structure** — the data did not exhibit nested or hierarchical groupings that HDBSCAN excels at detecting
- **Sufficient feature-space separation** — the customer data had enough natural separation for centroid-based methods to work well
- **Business interpretability** — K-Means clusters are easier to communicate to non-technical stakeholders (marketing teams, management)

---

## 2. Selecting the Number of Clusters (k)

This was one of the most critical decisions. We used two complementary methods:

### Elbow Method (k=2 to k=10)

The Within-Cluster Sum of Squares (WCSS) was computed for k values from 2 to 10. The "elbow" — the point of diminishing returns — appeared at **k=4**, indicating that additional clusters added geometric granularity without revealing substantively new behavioral patterns.

### Silhouette Analysis

Silhouette scores were computed for each k value. **k=3 achieved a slightly higher average silhouette score** than k=4.

### The Trade-off: Why k=4 Won

Despite k=3 having a marginally better silhouette score, we chose **k=4** because:

- **More informative segmentation** — 4 clusters revealed a segment (Promotion-Driven Explorers) that was merged and hidden in the 3-cluster solution
- **Business actionability** — each of the 4 clusters maps to a distinct marketing strategy
- **Minimal loss in separation quality** — the silhouette score difference was small and did not indicate meaningfully worse cluster cohesion
- **Interpretability over metric optimization** — in applied customer segmentation, the ability to act on segments is more valuable than marginal metric improvements

> *"While the silhouette analysis indicated a slightly higher average score for a three-cluster solution, configurations with four clusters provided a more informative segmentation structure without a meaningful loss in separation quality."*

---

## 3. Dimensionality Reduction

### PCA (Considered, Discarded)

Principal Component Analysis was imported and evaluated for dimensionality reduction prior to clustering. After analysis, **PCA was discarded** because:

- The **variance explained by the principal components was insufficient** to justify reducing the feature space
- Reducing dimensions would have caused **information loss** without a proportional gain in clustering performance
- The full feature set, after preprocessing, was manageable in size and did not require compression

### UMAP (Used for Visualization Only)

UMAP was used **exclusively for 2D projection** to visualize the clusters after K-Means was fitted — not as a preprocessing step for clustering. UMAP preserves local structure better than PCA for visualization purposes, making it ideal for presenting cluster separation.

The UMAP projection revealed both compact and diffuse clusters, with some segments exhibiting clear local cohesion while others displayed expected internal heterogeneity due to the continuous nature of customer spending behavior.

---

## 4. Feature Engineering Decisions

### Temporal Features
- **Birth date → Customer age**: Converted to a numeric feature for clustering
- **First transaction year → Years as customer (tenure)**: Captures loyalty duration

### Spending Feature Transformations
- **Log transformation** applied to all spending features (groceries, electronics, meat, fish, etc.) — these were heavily right-skewed, and log transform improved distributional properties for K-Means (which assumes roughly spherical clusters)

### Outlier Treatment
- **Winsorization** applied to: `children_at_home`, `number_complaints`, `distinct_stores_visited`, `years_as_customer` — capping extreme values rather than removing them, preserving high-value customers in the dataset

### Scaling: RobustScaler (not StandardScaler)
- **RobustScaler** uses median and IQR instead of mean and standard deviation
- More resistant to outliers that survived winsorization
- Prevents high-spending outliers from disproportionately influencing cluster assignments

### Features Removed
- **Latitude/Longitude**: Geographic coordinates did not contribute meaningful variance to the customer segmentation and could introduce noise
- **Customer ID/Name**: Identifiers, not features

### Feature Aggregation
- Semantically related spending categories were aggregated where business logic supported it, reducing redundancy while preserving interpretability

---

## 5. Data Quality Decisions

### Missing Values
- **Median imputation** was used for missing values, chosen over mean imputation due to the skewed nature of spending features

### Incoherence Detection
- **Promotion percentage validation**: Values were bounded to 0-100%, correcting data entry errors where promotion percentages exceeded logical bounds

### Correlation Analysis (Pearson)
- Correlation matrices were computed to identify multicollinearity between features
- Highly correlated features were candidates for aggregation or removal to prevent redundancy in the clustering space

---

## 6. Key Learnings

1. **Metrics are guides, not answers** — The silhouette score favored k=3, but business interpretability made k=4 the better choice. Always validate quantitative metrics against domain knowledge.

2. **Not every tool needs to be used** — HDBSCAN and PCA were evaluated but ultimately unnecessary. Choosing the right tool means knowing when a simpler approach works better.

3. **Preprocessing matters more than algorithm choice** — The quality of feature engineering, outlier treatment, and scaling had a greater impact on cluster quality than the choice between K-Means and HDBSCAN.

4. **RobustScaler > StandardScaler for real-world data** — Customer data is inherently messy with outliers. RobustScaler handled this better without requiring aggressive outlier removal.

5. **UMAP for visualization, not for clustering** — Using UMAP as a post-hoc visualization tool provided interpretable cluster plots without introducing the complexity of reduced-dimension clustering.
