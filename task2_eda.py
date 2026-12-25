"""CodeAlpha Task 2: Exploratory Data Analysis of books.csv (run Task 1 first)."""
import os

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import spearmanr

os.chdir(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv("books.csv")

print("QUESTIONS")
print("1. How are prices distributed?")
print("2. Which star ratings are most common?")
print("3. Do higher-rated books cost more?")

print("\nSTRUCTURE")
print("Rows, columns:", df.shape)
print(df.dtypes)
print(df.head())

print("\nDATA QUALITY")
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Repeated titles:", df["title"].duplicated().sum())

print("\nTRENDS AND ANOMALIES")
print(df[["price_gbp", "rating"]].describe().round(2))
print("\nBooks per rating:\n", df["rating"].value_counts().sort_index())
print("\nAverage price per rating:\n", df.groupby("rating")["price_gbp"].mean().round(2))
q1, q3 = df["price_gbp"].quantile([0.25, 0.75])
iqr = q3 - q1
outliers = df[(df["price_gbp"] < q1 - 1.5 * iqr) | (df["price_gbp"] > q3 + 1.5 * iqr)]
print("Price outliers (IQR method):", len(outliers))

print("\nHYPOTHESIS TEST")
print("H0: there is no monotonic relationship between rating and price.")
rho, p = spearmanr(df["rating"], df["price_gbp"])
print(f"Spearman rho = {rho:.3f}, p-value = {p:.3f}")
print("Reject H0" if p < 0.05 else "Fail to reject H0", "at the 5% level")

fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].hist(df["price_gbp"], bins=20, edgecolor="white")
axes[0].set(title="Price distribution", xlabel="Price (£)", ylabel="Books")
groups = [g["price_gbp"].values for _, g in df.groupby("rating")]
axes[1].boxplot(groups)
axes[1].set_xticklabels(sorted(df["rating"].unique()))
axes[1].set(title="Price by rating", xlabel="Stars", ylabel="Price (£)")
plt.tight_layout()
plt.savefig("eda_charts.png", dpi=150)
print("\nSaved eda_charts.png")
