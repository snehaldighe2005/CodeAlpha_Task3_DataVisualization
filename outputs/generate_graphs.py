
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("dataset/sales_data.csv")

# Convert date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

sns.set_theme(style="whitegrid")

# 1. Monthly Sales Trend
monthly = df.groupby(
    df["Order_Date"].dt.month
)["Sales"].sum()

plt.figure(figsize=(10, 5))
plt.plot(monthly.index, monthly.values,
         marker="o", color="blue")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("outputs/monthly_sales.png")
plt.close()

# 2. Category-wise Sales
category = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(9, 5))
sns.barplot(x=category.index, y=category.values,
            hue=category.index, palette="viridis",
            legend=False)
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("outputs/category_sales.png")
plt.close()

# 3. Region-wise Sales
region = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(7, 7))
plt.pie(region.values, labels=region.index,
        autopct="%1.1f%%", startangle=90)
plt.title("Region-wise Sales Distribution")
plt.tight_layout()
plt.savefig("outputs/region_sales.png")
plt.close()

# 4. Top 10 Products
products = df.groupby("Product")["Sales"].sum()
top_products = products.nlargest(10).sort_values()

plt.figure(figsize=(10, 6))
top_products.plot(kind="barh", color="teal")
plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("outputs/top_products.png")
plt.close()

# 5. Sales vs Profit
plt.figure(figsize=(9, 5))
sns.scatterplot(data=df, x="Sales", y="Profit",
                hue="Category", alpha=0.7)
plt.title("Sales vs Profit")
plt.tight_layout()
plt.savefig("outputs/sales_profit.png")
plt.close()

# 6. Monthly Sales vs Profit
monthly_comparison = df.groupby(
    df["Order_Date"].dt.month
)[["Sales", "Profit"]].sum()

plt.figure(figsize=(11, 5))
monthly_comparison.plot(kind="bar", figsize=(11, 5))
plt.title("Monthly Sales vs Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/monthly_sales_profit.png")
plt.close()

print("Successfully generated all 6 graphs!")
