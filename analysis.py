import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Load Data
# ----------------------------
df = pd.read_csv("data/sales_data.csv")

# ----------------------------
# Data Cleaning
# ----------------------------
df.dropna(inplace=True)

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Extract month
df['Month'] = df['Date'].dt.month

# ----------------------------
# Analysis
# ----------------------------

# 1. Sales by Product
product_sales = df.groupby('Product')['Total_Sales'].sum()

# 2. Monthly Sales Trend
monthly_sales = df.groupby('Month')['Total_Sales'].sum()

# ----------------------------
# Visualization 1: Bar Chart
# ----------------------------
plt.figure()
product_sales.plot(kind='bar')
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.close()

# ----------------------------
# Visualization 2: Line Chart
# ----------------------------
plt.figure()
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/monthly_sales_trend.png")
plt.close()

# ----------------------------
# Visualization 3: Pie Chart
# ----------------------------
plt.figure()
product_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.close()

print("Charts created successfully!")
