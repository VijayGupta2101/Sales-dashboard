import csv
import random
from datetime import date, timedelta

products = {
    "Laptop":    1200,
    "Smartphone": 800,
    "Headphones": 150,
    "Tablet":     600,
    "Smartwatch": 250,
    "Charger":     40,
    "Keyboard":    80,
    "Mouse":       50,
}

categories = {
    "Laptop":     "Electronics",
    "Smartphone": "Electronics",
    "Headphones": "Accessories",
    "Tablet":     "Electronics",
    "Smartwatch": "Wearables",
    "Charger":    "Accessories",
    "Keyboard":   "Accessories",
    "Mouse":      "Accessories",
}

regions = ["North", "South", "East", "West"]

random.seed(42)
start = date(2024, 1, 1)
rows = []

for i in range(500):
    d = start + timedelta(days=random.randint(0, 364))
    product = random.choice(list(products.keys()))
    qty = random.randint(1, 10)
    price = products[product]
    rows.append({
        "Order_ID":   f"ORD{1000+i}",
        "Date":       d.strftime("%Y-%m-%d"),
        "Month":      d.strftime("%B"),
        "Product":    product,
        "Category":   categories[product],
        "Region":     random.choice(regions),
        "Quantity":   qty,
        "Unit_Price": price,
        "Revenue":    qty * price,
    })

with open("sales_data.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("sales_data.csv generated with 500 records.")
