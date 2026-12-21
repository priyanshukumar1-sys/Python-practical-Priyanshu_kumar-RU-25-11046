# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 5 | Question: 5.1

import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent
data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 5, 500],
    [1002, "2026-01-03", "South", "Grocery", "Rice", 10, 60],
    [1003, "2026-01-04", "East", "Clothing", "Shirt", 4, 700],
    [1004, "2026-01-05", "West", "Electronics", "Keyboard", 3, 1200],
    [1005, "2026-01-06", "North", "Grocery", "Oil", 8, 150],
    [1006, "2026-01-07", "South", "Clothing", "Jeans", 2, 1400],
    [1007, "2026-01-08", "East", "Electronics", "Monitor", 2, 8500],
    [1008, "2026-01-09", "West", "Grocery", "Tea", 6, 250],
    [1009, "2026-01-10", "North", "Clothing", "Jacket", 1, 2200],
    [1010, "2026-01-11", "South", "Electronics", "Webcam", 4, 1800],
    [1011, "2026-01-12", "East", "Grocery", "Sugar", 12, 45],
    [1012, "2026-01-13", "West", "Clothing", "Shoes", 3, 1600],
    [1013, "2026-01-14", "North", "Electronics", "USB", None, 350],
    [1014, "2026-01-15", "South", "Grocery", "Flour", 7, None],
    [1015, "2026-01-16", "East", "Clothing", "Cap", 5, 300],
    [1016, "2026-01-17", "West", "Electronics", "Speaker", 2, 2100],
    [1017, "2026-01-18", "North", "Grocery", "Coffee", 4, 400],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # two intentional duplicate rows
csv_path = folder / "sales_data.csv"
df.to_csv(csv_path, index=False)

print("Original rows:", len(df))
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\nCleaned data:")
print(df.to_string(index=False))
print("\nLOC sample:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nILOC sample:")
print(df.iloc[:5, :4])
print("\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:")
print(df.describe(include="all"))
df.to_csv(folder / "sales_data_cleaned.csv", index=False)
