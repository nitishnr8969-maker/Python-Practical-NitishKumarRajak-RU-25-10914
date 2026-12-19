# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 5
# Question: 5.1

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent

rows = []

for i in range(1, 16):
    rows.append([
        i,
        f"2026-12-{i:02d}",
        ["North", "South", "East"][i % 3],
        ["Books", "Clothes"][i % 2],
        ["Notebook", "Shirt"][i % 2],
        None if i == 4 else i % 5 + 1,
        None if i == 7 else 100 + i * 10
    ])

df = pd.DataFrame(rows, columns=[
    "Order_ID", "Date", "Region", "Category",
    "Product", "Units_Sold", "Unit_Price"
])

df = pd.concat([df, df.iloc[:2]], ignore_index=True)
df.loc[2, "Region"] = None

df.to_csv(folder / "sales_input.csv", index=False)

df = df.drop_duplicates().copy()

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("North sales:")
print(df.loc[df["Region"] == "North"])

print("First five:")
print(df.iloc[:5])

summary = df.groupby(["Region", "Category"])["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print(summary)
print(df.describe())

df.to_csv(folder / "sales_clean.csv", index=False)
summary.to_csv(folder / "sales_summary.csv")