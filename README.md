# 📊 Sales Data Analysis — E-Commerce

A end-to-end data project simulating the workflow of a **Data Entry & Reporting Specialist**, from raw data cleaning to interactive dashboard publishing.

---

## 🗂️ Project Overview

This project uses a real-world e-commerce dataset (sourced from Kaggle) containing over 500,000 sales transactions. The goal is to clean, organize, and visualize the data to produce meaningful business insights.

**Role simulated:** Data Entry Specialist / Junior Data Analyst  
**Dataset:** E-Commerce Sales Dataset (Kaggle)  
**Period covered:** January – December 2010  
**Total records after cleaning:** 397,884 transactions  

---

## 🛠️ Tools Used

| Tool | Purpose |
|---|---|
| Python (Pandas) | Data cleaning & transformation |
| Microsoft Excel | Data validation, Pivot Tables, Dashboard |
| Tableau Public | Interactive data visualization |

---

## 📁 Project Structure

```
sales-data-project/
│
├── data/
│   ├── raw/               ← Original dataset from Kaggle
│   └── clean/             ← Cleaned dataset (sales_data_clean.xlsx)
│
├── scripts/
│   └── cleaning.py        ← Python data cleaning script
│
├── output/
│   └── sales_data_clean.xlsx  ← Final Excel file with Pivot Tables & Dashboard
│
└── dashboard/
    └── dashboard_screenshot.png  ← Excel dashboard screenshot
```

---

## ⚙️ Step 1 — Data Cleaning (Python)

Raw data issues identified and resolved:

| Issue | Action Taken |
|---|---|
| Redundant index column | Dropped |
| Missing `CustomerID` (135,080 rows) | Removed — transactions without customer data |
| `UnitPrice` using comma as decimal separator | Converted to float |
| `InvoiceDate` mixed date and time in one column | Split into separate `Date` and `Time` columns |
| Negative `Quantity` and `UnitPrice` (8,945 rows) | Removed — likely returns/cancellations |
| Inconsistent `Status` formatting | Standardized using `.str.title()` |

**Result:** Data reduced from 541,909 → 397,884 clean rows  
**New column added:** `TotalSales = Quantity × UnitPrice`

**Run the cleaning script:**
```bash
python3 scripts/cleaning.py
```

---

## 📊 Step 2 — Excel Pivot Tables & Dashboard

Four Pivot Tables created from the clean dataset:

1. **Monthly Sales Trend** — Total sales per month (Jan–Dec)
2. **Top 10 Products by Sales** — Ranked by Sum of TotalSales
3. **Sales by Country** — Quantity and revenue per country
4. **Sales by Customer Status** — Breakdown of Active / New / Inactive customers

**Key findings from Excel:**
- 📈 Sales peak in **November (£1.16M)** and **December (£1.09M)** — strong seasonal trend
- 🏆 Top product: **PAPER CRAFT, LITTLE BIRDIE** with £168,469 in sales
- 🌍 **United Kingdom** dominates with over 80% of total revenue
- 👥 **Active** customers account for ~61% of total sales

---

## 📈 Step 3 — Tableau Public Dashboard

An interactive dashboard built in Tableau Public featuring:

- 📉 **Line Chart** — Monthly Sales Trend
- 📊 **Bar Chart** — Top 10 Products by Sales
- 🗺️ **Map** — Sales by Country (color-coded by revenue)
- 🥧 **Pie Chart** — Sales by Customer Status

### 🔗 Live Dashboard
👉 [View on Tableau Public](https://public.tableau.com/app/profile/resta.sujono/viz/Book1_17754430774800/Dashboard1)

---

## 💡 Key Business Insights

1. **Seasonal spike in Q4** — November and December consistently outperform other months, suggesting strong holiday demand. Businesses should prepare inventory and staffing ahead of October.

2. **UK market dependency** — Over 80% of sales come from the United Kingdom. Expanding to high-potential markets like Germany, France, and Netherlands could reduce risk.

3. **High missing customer data** — 24.9% of transactions had no CustomerID, making customer-level analysis incomplete. Improving data entry practices at point-of-sale is recommended.

4. **Active customers drive revenue** — With 61% of sales from Active customers, retention strategies are more impactful than acquisition for this business.

---

## 👤 Author

**Resta Sujono**  
Aspiring Data Entry Specialist | Excel · Python · Tableau  
