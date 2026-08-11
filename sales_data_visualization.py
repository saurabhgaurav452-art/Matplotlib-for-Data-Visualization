import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv("sales_data.csv")

# Revenue by Category
category_sales = df.groupby("Category")["Revenue"].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("screenshots/revenue_by_category.png")
plt.show()

# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
category_profit.plot(kind="pie", autopct="%1.1f%%")
plt.title("Profit Distribution")
plt.xlabel("Distribution")
plt.ylabel("profit")
plt.tight_layout()
plt.savefig("screenshots/profit_distribution.png")
plt.show()

# Revenue by City
city_sales = df.groupby("City")["Revenue"].sum()

plt.figure(figsize=(8,5))
city_sales.plot(kind="bar")
plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("screenshots/revenue_by_city.png")
plt.show()

# Summary
print("\nTotal Revenue:", df["Revenue"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Orders:", len(df))