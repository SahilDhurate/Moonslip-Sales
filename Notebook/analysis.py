import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# ---------- 1. DATA LOAD ----------
df = pd.read_csv("data/cafe_sales_v2.csv")

print("Shape (rows, columns):", df.shape)
print(df.head())
print(df.dtypes)

# ---------- 2. DATA CHECK ----------
print("\nBlank values per column:")
print(df.isnull().sum())

# ---------- 3. OVERALL NUMBERS ----------
total_revenue = df["revenue"].sum()
total_profit = df["profit"].sum()
print("\nTotal Revenue:", total_revenue)
print("Total Profit:", total_profit)
print("Profit Margin %:", round(total_profit / total_revenue * 100, 1))
print("Total Orders:", df["order_id"].nunique())

# ---------- 4. DISH-WISE SUMMARY ----------
dish = df.groupby("item_name").agg(
    qty_sold=("quantity", "sum"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum"),
).reset_index()
dish["margin_pct"] = (dish["profit"] / dish["revenue"] * 100).round(1)
dish = dish.sort_values("qty_sold", ascending=False)
print("\nDISH SUMMARY:")
print(dish.to_string(index=False))
dish.to_csv("data/dish_summary.csv", index=False)

# ---------- 5. OUTLET-WISE SUMMARY ----------
outlet = df.groupby("outlet").agg(
    revenue=("revenue", "sum"),
    profit=("profit", "sum"),
    orders=("order_id", "nunique"),
).reset_index()
outlet["margin_pct"] = (outlet["profit"] / outlet["revenue"] * 100).round(1)
print("\nOUTLET SUMMARY:")
print(outlet.to_string(index=False))
outlet.to_csv("data/outlet_summary.csv", index=False)
# ---------- 6. ORDER TYPE ----------
otype = df.groupby("order_type")[["revenue", "profit"]].sum().reset_index()
print("\nORDER TYPE SUMMARY:")
print(otype.to_string(index=False))

# ---------- 7. CHARTS ----------

# Chart 1: dishes by quantity sold
plt.figure(figsize=(10, 6))
sns.barplot(data=dish, x="qty_sold", y="item_name", color="#4C72B0")
plt.title("Units Sold by Dish")
plt.xlabel("Units Sold")
plt.ylabel("")
plt.tight_layout()
plt.savefig("screenshots/01_units_by_dish.png", dpi=150)
plt.close()

# Chart 2: dishes by profit
dish_profit = dish.sort_values("profit", ascending=False)
plt.figure(figsize=(10, 6))
sns.barplot(data=dish_profit, x="profit", y="item_name", color="#55A868")
plt.title("Gross Profit by Dish")
plt.xlabel("Profit (Rs)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("screenshots/02_profit_by_dish.png", dpi=150)
plt.close()

# Chart 3: outlet profit
plt.figure(figsize=(8, 5))
sns.barplot(data=outlet, x="outlet", y="profit", color="#C44E52")
plt.title("Profit by Outlet")
plt.xlabel("")
plt.ylabel("Profit (Rs)")
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig("screenshots/03_profit_by_outlet.png", dpi=150)
plt.close()

# Chart 4: orders by hour (rush hours)
hourly = df.groupby("hour")["order_id"].nunique().reset_index()
plt.figure(figsize=(10, 5))
sns.lineplot(data=hourly, x="hour", y="order_id", marker="o", color="#8172B2")
plt.title("Orders by Hour of Day (Rush Hours)")
plt.xlabel("Hour")
plt.ylabel("Orders")
plt.xticks(range(9, 23))
plt.tight_layout()
plt.savefig("screenshots/04_orders_by_hour.png", dpi=150)
plt.close()

# Chart 5: heatmap, dish x outlet
pivot = df.pivot_table(index="item_name", columns="outlet",
                       values="quantity", aggfunc="sum")
plt.figure(figsize=(9, 7))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlOrRd")
plt.title("Units Sold: Dish x Outlet")
plt.xlabel("")
plt.ylabel("")
plt.tight_layout()
plt.savefig("screenshots/05_dish_outlet_heatmap.png", dpi=150)
plt.close()

print("\nDone! 5 charts saved in screenshots folder.")
