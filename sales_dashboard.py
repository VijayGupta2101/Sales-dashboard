"""
Sales Data Dashboard
Author: Vijay Gupta
GitHub: github.com/VijayGupta2101
Description: Analyzes sales data and generates visual insights using Pandas and Matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# ──────────────────────────────────────────────
# 1. LOAD DATA
# ──────────────────────────────────────────────
df = pd.read_csv("sales_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

print("=" * 50)
print("       SALES DATA DASHBOARD - 2024")
print("=" * 50)
print(f"\nTotal Records   : {len(df)}")
print(f"Total Revenue   : ₹{df['Revenue'].sum():,.0f}")
print(f"Total Units Sold: {df['Quantity'].sum():,}")
print(f"Avg Order Value : ₹{df['Revenue'].mean():,.0f}")
print(f"Best Product    : {df.groupby('Product')['Revenue'].sum().idxmax()}")
print(f"Best Region     : {df.groupby('Region')['Revenue'].sum().idxmax()}")
print(f"Best Category   : {df.groupby('Category')['Revenue'].sum().idxmax()}")
print("=" * 50)

# ──────────────────────────────────────────────
# 2. PREPARE INSIGHTS
# ──────────────────────────────────────────────

# Monthly revenue (sorted by calendar month)
month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]
monthly = df.groupby("Month")["Revenue"].sum().reindex(month_order).dropna()

# Revenue by product
by_product = df.groupby("Product")["Revenue"].sum().sort_values(ascending=True)

# Revenue by category
by_category = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)

# Revenue by region
by_region = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)

# Top 5 products by quantity sold
top_qty = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False).head(5)

# ──────────────────────────────────────────────
# 3. PLOT DASHBOARD
# ──────────────────────────────────────────────
fig, axes = plt.subplots(3, 2, figsize=(16, 18))
fig.suptitle("Sales Data Dashboard — 2024", fontsize=20, fontweight="bold", y=0.98)

BLUE   = "#2E75B6"
GREEN  = "#4CAF50"
ORANGE = "#FF9800"
COLORS = ["#2E75B6", "#4CAF50", "#FF9800", "#E53935", "#9C27B0", "#00BCD4", "#FF5722", "#795548"]

# ── Chart 1: Monthly Revenue (Line) ──
ax1 = axes[0, 0]
ax1.plot(monthly.index, monthly.values, marker="o", color=BLUE, linewidth=2.5, markersize=6)
ax1.fill_between(monthly.index, monthly.values, alpha=0.15, color=BLUE)
ax1.set_title("Monthly Revenue", fontsize=13, fontweight="bold")
ax1.set_xlabel("Month")
ax1.set_ylabel("Revenue (₹)")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax1.tick_params(axis="x", rotation=45)
ax1.grid(axis="y", linestyle="--", alpha=0.5)

# ── Chart 2: Revenue by Product (Horizontal Bar) ──
ax2 = axes[0, 1]
bars = ax2.barh(by_product.index, by_product.values, color=COLORS[:len(by_product)])
ax2.set_title("Revenue by Product", fontsize=13, fontweight="bold")
ax2.set_xlabel("Revenue (₹)")
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
for bar in bars:
    ax2.text(bar.get_width() + 5000, bar.get_y() + bar.get_height()/2,
             f"₹{bar.get_width()/1000:.0f}K", va="center", fontsize=9)
ax2.grid(axis="x", linestyle="--", alpha=0.5)

# ── Chart 3: Revenue by Category (Pie) ──
ax3 = axes[1, 0]
ax3.pie(by_category.values, labels=by_category.index, autopct="%1.1f%%",
        colors=COLORS[:len(by_category)], startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5})
ax3.set_title("Revenue by Category", fontsize=13, fontweight="bold")

# ── Chart 4: Revenue by Region (Bar) ──
ax4 = axes[1, 1]
ax4.bar(by_region.index, by_region.values, color=COLORS[:len(by_region)], width=0.5)
ax4.set_title("Revenue by Region", fontsize=13, fontweight="bold")
ax4.set_ylabel("Revenue (₹)")
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x/1000:.0f}K"))
ax4.grid(axis="y", linestyle="--", alpha=0.5)
for i, (region, val) in enumerate(by_region.items()):
    ax4.text(i, val + 5000, f"₹{val/1000:.0f}K", ha="center", fontsize=10, fontweight="bold")

# ── Chart 5: Top 5 Products by Quantity Sold (Bar) ──
ax5 = axes[2, 0]
ax5.bar(top_qty.index, top_qty.values, color=COLORS[:5], width=0.5)
ax5.set_title("Top 5 Products by Units Sold", fontsize=13, fontweight="bold")
ax5.set_ylabel("Units Sold")
ax5.grid(axis="y", linestyle="--", alpha=0.5)
for i, (prod, val) in enumerate(top_qty.items()):
    ax5.text(i, val + 2, str(val), ha="center", fontsize=10, fontweight="bold")

# ── Chart 6: KPI Summary Box ──
ax6 = axes[2, 1]
ax6.axis("off")
kpis = [
    ("Total Revenue",    f"₹{df['Revenue'].sum():,.0f}"),
    ("Total Orders",     f"{len(df):,}"),
    ("Units Sold",       f"{df['Quantity'].sum():,}"),
    ("Avg Order Value",  f"₹{df['Revenue'].mean():,.0f}"),
    ("Top Product",      df.groupby('Product')['Revenue'].sum().idxmax()),
    ("Top Region",       df.groupby('Region')['Revenue'].sum().idxmax()),
]
ax6.set_title("Key Performance Indicators", fontsize=13, fontweight="bold")
for i, (label, value) in enumerate(kpis):
    y = 0.88 - i * 0.15
    ax6.text(0.05, y, label + ":", fontsize=11, color="gray", transform=ax6.transAxes)
    ax6.text(0.55, y, value, fontsize=12, fontweight="bold", color=BLUE, transform=ax6.transAxes)

plt.tight_layout(rect=[0, 0, 1, 0.96])

# Save the dashboard
os.makedirs("output", exist_ok=True)
plt.savefig("output/sales_dashboard.png", dpi=150, bbox_inches="tight")
print("\nDashboard saved to output/sales_dashboard.png")
plt.show()
