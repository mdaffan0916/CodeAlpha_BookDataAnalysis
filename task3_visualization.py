"""CodeAlpha Task 3: Data Visualization dashboard (run Task 1 first)."""
import os

import matplotlib.pyplot as plt
import pandas as pd

os.chdir(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv("books.csv")

stars = range(1, 6)
counts = df["rating"].value_counts().reindex(stars, fill_value=0)
means = df.groupby("rating")["price_gbp"].mean().reindex(stars)
bands = pd.cut(df["price_gbp"], [0, 20, 40, float("inf")],
               labels=["Up to £20", "£20 to £40", "Over £40"]).value_counts(sort=False)

fig, ax = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle(f"Book Store Dashboard: {len(df)} books, "
             f"median price £{df['price_gbp'].median():.2f}",
             fontsize=16, fontweight="bold")

ax[0, 0].hist(df["price_gbp"], bins=20, color="#4C72B0", edgecolor="white")
ax[0, 0].axvline(df["price_gbp"].median(), color="black", linestyle="--", label="Median")
ax[0, 0].legend()
ax[0, 0].set(title="How are prices spread?", xlabel="Price (£)", ylabel="Books")

bars = ax[0, 1].bar(counts.index, counts.values, color="#DD8452")
ax[0, 1].bar_label(bars)
ax[0, 1].set(title=f"Most common rating: {counts.idxmax()} star(s)",
             xlabel="Stars", ylabel="Books")

bars = ax[1, 0].bar(means.index, means.values, color="#55A868")
ax[1, 0].bar_label(bars, fmt="£%.1f")
ax[1, 0].set(title=f"Average price by rating (gap: £{means.max() - means.min():.2f})",
             xlabel="Stars", ylabel="Average price (£)")

ax[1, 1].pie(bands.values, labels=bands.index, autopct="%1.0f%%", startangle=90)
ax[1, 1].set_title("Share of books by price band")

plt.tight_layout()
plt.savefig("dashboard.png", dpi=150)
print("Saved dashboard.png")
plt.show()
