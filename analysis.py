"""Superstore sales analysis. Run: python analysis.py (needs pandas)."""
import pandas as pd

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")
df["Order Date"] = pd.to_datetime(df["Order Date"])


def summary(key):
    t = df.groupby(key, observed=True)[["Sales", "Profit"]].sum()
    t["Margin %"] = t["Profit"] / t["Sales"] * 100
    return t.round(1)


print("Rows, columns:", df.shape)
print("Missing values:", df.isna().sum().sum())
sales, profit = df["Sales"].sum(), df["Profit"].sum()
print(f"Sales: {sales:,.0f}  Profit: {profit:,.0f}  Margin: {profit / sales:.1%}")
print("Orders:", df["Order ID"].nunique(), " Customers:", df["Customer ID"].nunique())

bands = pd.cut(df["Discount"], [-1, 0, 0.2, 0.4, 1],
               labels=["No discount", "Up to 20%", "20-40%", "Above 40%"])
for title, key in [("Year", df["Order Date"].dt.year), ("Month", df["Order Date"].dt.month),
                   ("Category", "Category"), ("Sub-Category", "Sub-Category"),
                   ("Region", "Region"), ("Segment", "Segment"), ("Discount", bands)]:
    print(f"\n--- {title} ---\n{summary(key)}")

for col in ["Product Name", "State"]:
    t = df.groupby(col)["Profit"].sum().sort_values()
    print(f"\nLowest profit by {col}:\n{t.head()}\nHighest:\n{t.tail()}")
