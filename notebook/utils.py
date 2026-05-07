import pandas as pd

def q_summary_long(df, cluster_col, cols):
    data = df[[cluster_col] + cols].copy()
    for col in cols:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    grouped = data.groupby(cluster_col)[cols]
    q25 = grouped.quantile(0.25)
    med = grouped.quantile(0.50)
    q75 = grouped.quantile(0.75)

    return (
        med.stack().rename("median").to_frame()
        .join(q25.stack().rename("q25"))
        .join(q75.stack().rename("q75"))
        .reset_index()
        .rename(columns={"level_1": "feature"})
    )
