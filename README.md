# 📊 Sales Data Dashboard

A Python-based data analysis project that generates visual insights from sales data using **Pandas** and **Matplotlib**.

---

## 📌 Features

- Monthly revenue trend (line chart)
- Revenue breakdown by product (horizontal bar chart)
- Revenue distribution by category (pie chart)
- Regional sales comparison (bar chart)
- Top 5 products by units sold
- KPI summary panel (Total Revenue, Orders, Units Sold, Avg Order Value)

---

## 🛠️ Tech Stack

| Tool       | Purpose                  |
|------------|--------------------------|
| Python     | Core programming language |
| Pandas     | Data loading & analysis  |
| Matplotlib | Data visualization       |
| Jupyter    | Interactive notebook     |

---

## 📁 Project Structure

```
sales-data-dashboard/
│
├── generate_data.py        # Generates sample sales CSV (500 records)
├── sales_dashboard.py      # Main Python script
├── Sales_Dashboard.ipynb   # Jupyter Notebook version
├── sales_data.csv          # Auto-generated dataset
├── output/
│   └── sales_dashboard.png # Saved dashboard image
└── README.md
```

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/VijayGupta2101/sales-data-dashboard.git
cd sales-data-dashboard
```

**2. Install dependencies**
```bash
pip install pandas matplotlib
```

**3. Generate the dataset**
```bash
python generate_data.py
```

**4. Run the dashboard**
```bash
python sales_dashboard.py
```

Or open `Sales_Dashboard.ipynb` in Jupyter Notebook.

---

## 📊 Dashboard Preview

![Sales Dashboard](output/sales_dashboard.png)

---

## 📈 Key Insights (Sample Data)

- **Total Revenue:** ₹11,27,710
- **Total Orders:** 500
- **Units Sold:** 2,775
- **Best Product:** Laptop
- **Best Region:** East
- **Best Category:** Electronics

---

## 👤 Author

**Vijay Gupta**
- GitHub: [github.com/VijayGupta2101](https://github.com/VijayGupta2101)
- LinkedIn: [linkedin.com/in/vijay-gupta-57b757326](https://linkedin.com/in/vijay-gupta-57b757326)
