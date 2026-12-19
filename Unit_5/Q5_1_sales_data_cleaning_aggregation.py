# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

import numpy as np
import pandas as pd

data = {
    "Order_ID": list(range(1001, 1017)),
    "Date": pd.date_range("2026-11-01", periods=16, freq="2D").strftime("%Y-%m-%d"),
    "Region": ["North", "South", "East", "West", "North", None, "East", "West",
               "South", "North", "East", "West", "South", "North", "East", "West"],
    "Category": ["Electronics", "Furniture", "Stationery", "Electronics", "Furniture", "Stationery",
                 "Electronics", "Furniture", "Stationery", "Electronics", "Furniture", "Stationery",
                 "Electronics", "Furniture", "Stationery", "Electronics"],
    "Product": ["Laptop", "Chair", "Pen", "Phone", "Desk", "Notebook", "Tablet", "Shelf",
                "Marker", "Monitor", "Sofa", "Folder", "Camera", None, "Stapler", "Speaker"],
    "Units_Sold": [5, 8, 120, 10, 4, 90, np.nan, 6, 75, 7, 3, 110, 4, 5, 60, 9],
    "Unit_Price": [55000, 3200, 10, 22000, 8500, 45, 30000, 4100, np.nan, 14000, 25000, 25, 38000, 9500, 120, np.nan],
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)

print("Raw shape:", df.shape)
print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
print("Shape after removing duplicates:", df.shape)

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Product"] = df["Product"].fillna(df["Product"].mode()[0])

units = df.set_index("Order_ID")["Units_Sold"]
price = df.set_index("Order_ID")["Unit_Price"]
total_sales = units * price
df["Total_Sales"] = df["Order_ID"].map(total_sales)

print("\nCleaned data:\n", df)
print("\nloc - North region orders:\n", df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nloc - sales above 100000:\n", df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
print("\niloc - first 3 rows, first 4 columns:\n", df.iloc[:3, :4])

print("\nSummary by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nSummary by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())
