import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

# MENU: item: (category, price, cost, popularity)
menu = {
    "Cappuccino":        ("Coffee",   120, 40, 10),
    "Cold Coffee":       ("Coffee",   140, 45, 12),
    "Espresso":          ("Coffee",    90, 25, 4),
    "Hot Chocolate":     ("Beverage", 150, 55, 5),
    "Lemon Iced Tea":    ("Beverage", 110, 30, 6),
    "Mojito":            ("Beverage", 130, 35, 5),
    "Veg Sandwich":      ("Snacks",   130, 50, 9),
    "Cheese Burger":     ("Snacks",   180, 80, 8),
    "French Fries":      ("Snacks",   120, 35, 11),
    "Pasta":             ("Meals",    220, 90, 6),
    "Pizza Slice":       ("Meals",    160, 65, 7),
    "Chocolate Brownie": ("Dessert",  140, 45, 8),
    "Cheesecake":        ("Dessert",  200, 85, 2),
    "Waffle":            ("Dessert",  170, 60, 3),
}
items = list(menu.keys())

# OUTLETS: apne asli outlet ke naam yahan badal dena
outlets = {
    "Moonslip - College Road": {
        "traffic": 1.0,
        "boost": {"Cold Coffee": 1.5, "French Fries": 1.4, "Veg Sandwich": 1.3},
        "order_type_weights": [50, 30, 12, 8],
    },
    "Moonslip - City Mall": {
        "traffic": 1.4,
        "boost": {"Pasta": 1.6, "Cheesecake": 1.8, "Pizza Slice": 1.4, "Mojito": 1.3},
        "order_type_weights": [60, 15, 15, 10],
    },
    "Moonslip - Highway Point": {
        "traffic": 0.8,
        "boost": {"Cheese Burger": 1.6, "Espresso": 1.5, "Hot Chocolate": 1.3},
        "order_type_weights": [25, 55, 12, 8],
    },
}

order_types = ["Dine-in", "Takeaway", "Zomato", "Swiggy"]
payments = ["UPI", "Cash", "Card"]
customer_types = ["Student", "Regular", "Tourist"]
hours = list(range(9, 23))
hour_weights = [2, 3, 5, 8, 8, 4, 3, 5, 9, 9, 8, 5, 3, 2]

start = datetime(2026, 1, 1)
rows = []
order_id = 1000

for outlet, cfg in outlets.items():
    item_weights = [menu[i][3] * cfg["boost"].get(i, 1) for i in items]

    for day in range(180):
        date = start + timedelta(days=day)
        is_weekend = date.weekday() >= 5
        base = random.randint(30, 42) if is_weekend else random.randint(20, 30)
        orders_today = int(base * cfg["traffic"])

        for _ in range(orders_today):
            order_id += 1
            hour = random.choices(hours, weights=hour_weights)[0]
            minute = random.randint(0, 59)
            order_type = random.choices(order_types, weights=cfg["order_type_weights"])[0]
            payment = "UPI" if order_type in ("Zomato", "Swiggy") else random.choice(payments)
            customer = random.choice(customer_types)

            for _ in range(random.randint(1, 3)):
                item = random.choices(items, weights=item_weights)[0]
                category, price, cost, _pop = menu[item]
                rows.append({
                    "order_id": order_id,
                    "date": date.strftime("%Y-%m-%d"),
                    "time": f"{hour:02d}:{minute:02d}",
                    "outlet": outlet,
                    "order_type": order_type,
                    "item_name": item,
                    "category": category,
                    "quantity": random.randint(1, 2),
                    "price": price,
                    "cost_price": cost,
                    "payment_mode": payment,
                    "customer_type": customer,
                })

df = pd.DataFrame(rows)
df["revenue"] = df["quantity"] * df["price"]
df["total_cost"] = df["quantity"] * df["cost_price"]
df["profit"] = df["revenue"] - df["total_cost"]
d = pd.to_datetime(df["date"])
df["month_no"] = d.dt.month
df["month"] = d.dt.strftime("%b")
df["weekday"] = d.dt.strftime("%a")
df["hour"] = df["time"].str[:2].astype(int)
df.to_csv("data/cafe_sales_v2.csv", index=False)

print("Rows:", len(df))
print(df["outlet"].value_counts())
print(df["order_type"].value_counts())