# 1. Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 2. Load Dataset
df = pd.read_csv("JIOMART_Clean_Data.csv")


# 3. Create Output Folder
output_folder = "JioMart_Python_Results"
os.makedirs(output_folder, exist_ok=True)


# 4. Dataset Overview
print("\nDATASET OVERVIEW")
print("-" * 50)

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.head())
print(df.dtypes)


# 5. Missing Values & Duplicate Analysis
print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATES")
print(df.duplicated().sum())


# 6. Remove Duplicate Records
df.drop_duplicates(inplace=True)


# 7. Date Conversion
df["OrderDate.1"] = pd.to_datetime(
    df["OrderDate.1"], errors="coerce"
)

df["ShipDate.1"] = pd.to_datetime(
    df["ShipDate.1"], errors="coerce"
)


# 8. Calculate Missing Analytical Columns
if "Sales" not in df.columns and "Unit Price" in df.columns and "Quantity" in df.columns:
    df["Sales"] = df["Unit Price"] * df["Quantity"]

if "Profit" not in df.columns and "Sales" in df.columns and "Total Cost" in df.columns:
    df["Profit"] = df["Sales"] - df["Total Cost"]

if "shipping days" not in df.columns:
    df["shipping days"] = (
        df["ShipDate.1"] - df["OrderDate.1"]
    ).dt.days

if "Discount_Amount" not in df.columns and "Sales" in df.columns and "DiscountPct" in df.columns:
    df["Discount_Amount"] = df["Sales"] * df["DiscountPct"]

if "Profit Margin" not in df.columns and "Sales" in df.columns and "Profit" in df.columns:
    df["Profit Margin"] = np.where(
        df["Sales"] != 0,
        df["Profit"] / df["Sales"] * 100,
        0
    )


# 9. Export Cleaned Dataset
df.to_csv(
    os.path.join(output_folder, "Python_Cleaned_Data.csv"),
    index=False
)

print("\nDATA CLEANING COMPLETED")


# 10. Key Performance Indicators (KPIs)
print("\nKEY PERFORMANCE INDICATORS")
print("-" * 50)

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["OrderID"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["ProductID"].nunique()
total_quantity = df["Quantity"].sum()

avg_order_value = (
    total_sales / total_orders if total_orders else 0
)

profit_margin = (
    total_profit / total_sales * 100 if total_sales else 0
)

kpis = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Orders",
        "Total Customers",
        "Total Products",
        "Total Quantity",
        "Average Order Value",
        "Profit Margin (%)"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_customers,
        total_products,
        total_quantity,
        avg_order_value,
        profit_margin
    ]
})

print(kpis)

kpis.to_csv(
    os.path.join(output_folder, "KPI_Summary.csv"),
    index=False
)


# 11. Sales Trend Analysis
# Yearly, Monthly, Quarterly & Daily Sales

df["Year"] = df["OrderDate.1"].dt.year
df["Month"] = df["OrderDate.1"].dt.month
df["Month_Name"] = df["OrderDate.1"].dt.month_name()
df["Quarter"] = df["OrderDate.1"].dt.quarter

yearly_sales = df.groupby("Year")["Sales"].sum()

monthly_sales = (
    df.groupby(df["OrderDate.1"].dt.to_period("M"))["Sales"]
    .sum()
)

quarterly_sales = (
    df.groupby(["Year", "Quarter"])["Sales"]
    .sum()
)

daily_sales = (
    df.groupby(df["OrderDate.1"].dt.day_name())["Sales"]
    .sum()
)

print("\nYEARLY SALES")
print(yearly_sales)

print("\nMONTHLY SALES")
print(monthly_sales)

print("\nQUARTERLY SALES")
print(quarterly_sales)

print("\nDAILY SALES")
print(daily_sales)

yearly_sales.to_csv(
    os.path.join(output_folder, "Yearly_Sales.csv")
)

monthly_sales_df = monthly_sales.reset_index()
monthly_sales_df["OrderDate.1"] = monthly_sales_df["OrderDate.1"].astype(str)

monthly_sales_df.to_csv(
    os.path.join(output_folder, "Monthly_Sales.csv"),
    index=False
)

quarterly_sales.to_csv(
    os.path.join(output_folder, "Quarterly_Sales.csv")
)

daily_sales.to_csv(
    os.path.join(output_folder, "Daily_Sales.csv")
)


# 12. Month-over-Month (MoM) Growth Analysis

monthly_growth = monthly_sales.pct_change() * 100

monthly_growth_df = monthly_growth.reset_index()
monthly_growth_df["OrderDate.1"] = monthly_growth_df["OrderDate.1"].astype(str)

print("\nMONTHLY SALES GROWTH (%)")
print(monthly_growth)

monthly_growth_df.to_csv(
    os.path.join(output_folder, "Monthly_Sales_Growth.csv"),
    index=False
)


# 13. Monthly Sales Visualization

plt.figure(figsize=(12, 6))
plt.plot(monthly_sales.index.astype(str), monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Monthly_Sales_Trend.png"))
plt.close()


# 14. Yearly Sales Visualization

plt.figure(figsize=(10, 5))
plt.bar(yearly_sales.index, yearly_sales.values / 10000000)
plt.title("Yearly Sales")
plt.xlabel("Year")
plt.ylabel("Sales (₹ Crores)")
plt.tight_layout()
plt.savefig(output_folder + "/Yearly_Sales.png")
plt.close()


# 15. Product Analysis
# Top 10 & Bottom 10 Products by Sales

product_sales = (
    df.groupby("ProductName")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

top_10_products = product_sales.head(10)
bottom_10_products = product_sales.tail(10)

print("\nTOP 10 PRODUCTS BY SALES")
print(top_10_products)

print("\nBOTTOM 10 PRODUCTS BY SALES")
print(bottom_10_products)

product_sales.to_csv(
    os.path.join(output_folder, "Product_Sales.csv")
)

top_10_products.to_csv(
    os.path.join(output_folder, "Top_10_Products.csv")
)

bottom_10_products.to_csv(
    os.path.join(output_folder, "Bottom_10_Products.csv")
)


# 16. Top 10 Products Visualization

plt.figure(figsize=(10, 6))
top_10_products.sort_values().plot(kind="barh")
plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Top_10_Products.png"))
plt.close()


# 17. Product Profit Analysis
# Top Profit-Making & Loss-Making Products

product_profit = (
    df.groupby("ProductName")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

top_profit_products = product_profit.head(10)
loss_products = product_profit[product_profit < 0].sort_values()

print("\nTOP 10 PRODUCTS BY PROFIT")
print(top_profit_products)

print("\nLOSS-MAKING PRODUCTS")
print(loss_products)

product_profit.to_csv(
    os.path.join(output_folder, "Product_Profit.csv")
)

loss_products.to_csv(
    os.path.join(output_folder, "Loss_Making_Products.csv")
)


# 18. Category Analysis
# Sales by Category

category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCATEGORY SALES")
print(category_sales)

category_sales.to_csv(
    os.path.join(output_folder, "Category_Sales.csv")
)


# 19. Category Sales Visualization

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Category_Sales.png"))
plt.close()


# 20. Subcategory Analysis
# Sales by Subcategory

subcategory_sales = (
    df.groupby("SubCategory")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSUBCATEGORY SALES")
print(subcategory_sales)

subcategory_sales.to_csv(
    os.path.join(output_folder, "Subcategory_Sales.csv")
)


# 21. Category Profit Analysis

category_profit = (
    df.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCATEGORY PROFIT")
print(category_profit)

category_profit.to_csv(
    os.path.join(output_folder, "Category_Profit.csv")
)


# 22. Customer Analysis
# Top 10 Customers by Sales

customer_sales = (
    df.groupby("CustomerID")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

top_10_customers = customer_sales.head(10)

print("\nTOP 10 CUSTOMERS BY SALES")
print(top_10_customers)

customer_sales.to_csv(
    os.path.join(output_folder, "Customer_Sales.csv")
)

top_10_customers.to_csv(
    os.path.join(output_folder, "Top_10_Customers.csv")
)


# 23. Customer Segment Analysis
# Sales by Customer Segment

segment_sales = (
    df.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSEGMENT SALES")
print(segment_sales)

segment_sales.to_csv(
    os.path.join(output_folder, "Segment_Sales.csv")
)


# 24. Segment Sales Visualization

plt.figure(figsize=(8, 5))
segment_sales.plot(kind="bar")
plt.title("Sales by Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Segment_Sales.png"))
plt.close()


# 25. Geographical Analysis
# Region-wise Sales

region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nREGION SALES")
print(region_sales)

region_sales.to_csv(
    os.path.join(output_folder, "Region_Sales.csv")
)


# 26. Region Sales Visualization

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Region_Sales.png"))
plt.close()


# 27. State Analysis
# Top 10 States by Sales

state_sales = (
    df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 STATES BY SALES")
print(state_sales.head(10))

state_sales.to_csv(
    os.path.join(output_folder, "State_Sales.csv")
)


# 28. City Analysis
# Top 10 Cities by Sales

city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 CITIES BY SALES")
print(city_sales.head(10))

city_sales.to_csv(
    os.path.join(output_folder, "City_Sales.csv")
)


# 29. Discount Analysis
# Discount-wise Sales & Transactions

discount_analysis = df.groupby("DiscountPct").agg(
    Total_Sales=("Sales", "sum"),
    Transactions=("Sales", "count")
).sort_index()

print("\nDISCOUNT ANALYSIS")
print(discount_analysis)

discount_analysis.to_csv(
    os.path.join(output_folder, "Discount_Analysis.csv")
)


# 30. Total Discount Analysis

if "Discount_Amount" in df.columns:

    total_discount = df["Discount_Amount"].sum()

    print("\nTOTAL DISCOUNT AMOUNT")
    print(total_discount)


# 31. Discount Bucket Analysis
# Profit by Discount Range

df["Discount_Bucket"] = pd.cut(
    df["DiscountPct"],
    bins=[-0.001, 0.05, 0.10, 0.20, 0.50, 1.0],
    labels=["0-5%", "5-10%", "10-20%", "20-50%", "50%+"]
)

discount_profit = (
    df.groupby("Discount_Bucket", observed=False)["Profit"]
    .sum()
)

print("\nPROFIT BY DISCOUNT BUCKET")
print(discount_profit)

discount_profit.to_csv(
    os.path.join(output_folder, "Discount_Bucket_Profit.csv")
)


# 32. Return Analysis
# Return Status Count

return_analysis = df["ReturnStatus"].value_counts()

print("\nRETURN STATUS")
print(return_analysis)

return_analysis.to_csv(
    os.path.join(output_folder, "Return_Status.csv")
)


# 33. Return Status Visualization

plt.figure(figsize=(8, 5))
return_analysis.plot(kind="bar")
plt.title("Orders by Return Status")
plt.xlabel("Return Status")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Return_Status.png"))
plt.close()


# 34. Return Sales Analysis
# Sales by Return Status

return_sales = (
    df.groupby("ReturnStatus")["Sales"]
    .sum()
)

print("\nSALES BY RETURN STATUS")
print(return_sales)

return_sales.to_csv(
    os.path.join(output_folder, "Return_Sales.csv")
)


# 35. Shipping Analysis
# Sales & Orders by Ship Mode

shipmode_analysis = df.groupby("ShipMode").agg(
    Total_Sales=("Sales", "sum"),
    Orders=("Sales", "count")
)

print("\nSHIP MODE ANALYSIS")
print(shipmode_analysis)

shipmode_analysis.to_csv(
    os.path.join(output_folder, "ShipMode_Analysis.csv")
)


# 36. Shipping Duration Analysis
# Average Shipping Days

avg_shipping_days = df["shipping days"].mean()

print("\nAVERAGE SHIPPING DAYS")
print(avg_shipping_days)


# 37. Ship Mode Delivery Analysis
# Average Delivery Duration by Ship Mode

shipping_analysis = (
    df.groupby("ShipMode")["shipping days"]
    .mean()
)

print("\nSHIPPING DAYS BY SHIP MODE")
print(shipping_analysis)

shipping_analysis.to_csv(
    os.path.join(output_folder, "Shipping_Days_Analysis.csv")
)


# 38. Sales Channel Analysis
# Sales by Channel

channel_sales = (
    df.groupby("SalesChannel")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSALES BY CHANNEL")
print(channel_sales)

channel_sales.to_csv(
    os.path.join(output_folder, "Sales_Channel.csv")
)


# 39. Sales Channel Visualization

plt.figure(figsize=(8, 5))
channel_sales.plot(kind="bar")
plt.title("Sales by Channel")
plt.xlabel("Channel")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Sales_Channel.png"))
plt.close()


# 40. Payment Method Analysis
# Sales by Payment Method

payment_sales = (
    df.groupby("PaymentMethod")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSALES BY PAYMENT METHOD")
print(payment_sales)

payment_sales.to_csv(
    os.path.join(output_folder, "Payment_Method_Sales.csv")
)


# 41. Payment Method Visualization

plt.figure(figsize=(8, 5))
payment_sales.plot(kind="bar")
plt.title("Sales by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "Payment_Method_Sales.png"))
plt.close()


# 42. Order Priority Analysis
# Order Count by Priority

priority_analysis = df["OrderPriority"].value_counts()

print("\nORDER PRIORITY ANALYSIS")
print(priority_analysis)

priority_analysis.to_csv(
    os.path.join(output_folder, "Order_Priority.csv")
)


# 43. Profitability Analysis
# Profitable, Loss & Break-even Classification

df["Profit_Status"] = np.where(
    df["Profit"] > 0, "Profitable",
    np.where(df["Profit"] < 0, "Loss", "Break-even")
)

profitability_analysis = df["Profit_Status"].value_counts()

print("\nPROFITABILITY CLASSIFICATION")
print(profitability_analysis)

profitability_analysis.to_csv(
    os.path.join(output_folder, "Profitability_Classification.csv")
)


# 44. Profit by Region

profit_by_region = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nPROFIT BY REGION")
print(profit_by_region)

profit_by_region.to_csv(
    os.path.join(output_folder, "Profit_by_Region.csv")
)


# 45. Top 5 Products in Each Category
# Category-wise Product Ranking

category_product_sales = (
    df.groupby(["Category", "ProductName"])["Sales"]
    .sum()
    .reset_index()
)

category_product_sales["Rank"] = (
    category_product_sales.groupby("Category")["Sales"]
    .rank(method="dense", ascending=False)
)

top_products_per_category = (
    category_product_sales[
        category_product_sales["Rank"] <= 5
    ].sort_values(["Category", "Rank"])
)

print("\nTOP 5 PRODUCTS IN EACH CATEGORY")
print(top_products_per_category)

top_products_per_category.to_csv(
    os.path.join(output_folder, "Top_5_Products_Per_Category.csv"),
    index=False
)


# 46. Above Average Customer Analysis
# Customers Generating Above-average Sales

customer_revenue = df.groupby("CustomerID")["Sales"].sum()

above_average_customers = customer_revenue[
    customer_revenue > customer_revenue.mean()
]

print("\nABOVE AVERAGE CUSTOMERS")
print(above_average_customers)

above_average_customers.to_csv(
    os.path.join(output_folder, "Above_Average_Customers.csv")
)


# 47. Top Product by Region
# Best-selling Product in Each Region

regional_products = (
    df.groupby(["Region", "ProductName"])["Sales"]
    .sum()
    .reset_index()
)

regional_products["Rank"] = (
    regional_products.groupby("Region")["Sales"]
    .rank(method="dense", ascending=False)
)

top_products_region = regional_products[
    regional_products["Rank"] == 1
].sort_values("Region")

print("\nTOP PRODUCT IN EACH REGION")
print(top_products_region)

top_products_region.to_csv(
    os.path.join(output_folder, "Top_Product_Per_Region.csv"),
    index=False
)


# 48. Cumulative Sales Analysis
# Cumulative Sales Contribution

cumulative_sales = df.sort_values(
    "Sales", ascending=False
).copy()

cumulative_sales["Cumulative_Sales"] = (
    cumulative_sales["Sales"].cumsum()
)

cumulative_sales["Cumulative_Sales_Pct"] = (
    cumulative_sales["Cumulative_Sales"] / total_sales * 100
) if total_sales else 0

cumulative_sales.to_csv(
    os.path.join(output_folder, "Cumulative_Sales_Analysis.csv"),
    index=False
)


# 49. Correlation Analysis
# Relationship between Sales, Profit & Quantity

correlation = df[["Sales", "Profit", "Quantity"]].corr()

print("\nCORRELATION ANALYSIS")
print(correlation)

correlation.to_csv(
    os.path.join(output_folder, "Correlation_Analysis.csv")
)


# 50. Correlation Visualization

plt.figure(figsize=(7, 5))
plt.imshow(correlation, interpolation="nearest")
plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=45
)
plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)
plt.colorbar()
plt.title("Correlation Analysis")
plt.tight_layout()
plt.savefig(
    os.path.join(output_folder, "Correlation_Analysis.png")
)
plt.close()


# 51. Export Final Analytical Dataset

df.to_csv(
    os.path.join(output_folder, "Final_Analytical_Data.csv"),
    index=False
)


# 52. Analysis Completion

print("\n" + "=" * 50)
print("PYTHON ANALYSIS COMPLETED")
print("=" * 50)

print("All reports and charts saved in:", output_folder)
