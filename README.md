# Digital Banking Analytics

End-to-end data analytics project simulating a Vietnamese digital bank,
covering customer behavior analysis, KPI reporting, interactive dashboard,
and churn prediction.

---

## Project Overview

| Item | Detail |
|---|---|
| Domain | Digital Banking / Fintech |
| Dataset | Synthetic — 5,000 customers, 500,000 transactions |
| Tools | Python, SQL Server, Power BI |
| Target | Data Analyst roles at MoMo, Zalo, TymeX |

---

## Business Questions Answered

1. Who are our customers and how are they distributed?
2. Which customer segment generates the most revenue?
3. How many Monthly Active Users (MAU) do we have?
4. What is our churn rate and which group is most at risk?
5. What are the peak transaction hours?
6. Which customers are likely to churn next month?

---

## Project Structure

```
digital-bank-analytics/
├── data/
│   ├── generate_data.py     # Synthetic data generator
│   ├── customers.csv
│   ├── accounts.csv
│   ├── transactions.csv
│   ├── products.csv
│   └── subscriptions.csv
├── notebooks/
│   ├── phase2_eda.ipynb         # Exploratory Data Analysis
│   └── phase5_rfm.ipynb         # RFM + Churn Prediction
├── sql/
│   ├── 01_customer_overview.sql
│   ├── 02_revenue_by_segment.sql
│   ├── 03_mau_monthly.sql
│   ├── 04_churn_cohort.sql
│   ├── 05_top10_customers.sql
│   ├── 06_arpu_monthly.sql
│   ├── 07_success_rate_by_channel.sql
│   ├── 08_rank_within_segment.sql
│   ├── 09_mom_growth.sql
│   └── 10_kpi_dashboard.sql
├── dashboard/
│   └── digital_bank.pbix        # Power BI Dashboard
└── reports/
├── 01_customer_overview.png
├── 02_transaction_overview.png
├── 03_churn_analysis.png
├── 04_rfm_analysis.png
└── 05_churn_prediction.png

```

## Dataset Schema

**5 tables, 4 relationships:**

```
customers (5,000)
    │
    ├──── accounts (5,000)
    │         │
    │         └──── transactions (500,000)
    │
    └──── subscriptions (10,000)
              │
              └──── products (5)
```


| Table | Rows | Key Columns |
|---|---|---|
| customers | 5,000 | segment, city, is_churned, kyc_status |
| accounts | 5,000 | account_type, balance, status |
| transactions | 500,000 | amount, txn_type, channel, status |
| products | 5 | category, monthly_fee, interest_rate |
| subscriptions | 10,000 | product_id, status |

---

## Phase Summary

### Phase 1 — Data Generation
- Generated synthetic Vietnamese banking dataset using Faker + NumPy
- Designed realistic distributions: 15% churn rate, 55% App transactions,
  40% customers in HCM

### Phase 2 — Exploratory Data Analysis
- Analyzed 5,000 customers across 5 cities and 4 segments
- Identified HCM + Hanoi account for 71% of customer base
- Found Mass segment (50%) has lowest revenue per customer
- Churn rate consistent at 15.8% across segments

**Key Insights:**
- HCM and Hanoi dominate at 71% of total customers
- Platinum segment: only 5% of customers but highest revenue per customer
- Peak transaction hour: 7AM — aligns with morning commute
- KYC pending customers have significantly higher churn rate

### Phase 3 — SQL Analysis
- 10 KPI queries covering MAU, ARPU, MoM Growth, Churn Cohort
- Advanced SQL: CTEs, Window Functions (ROW_NUMBER, LAG, SUM OVER)
- Database: SQL Server with Vietnamese_CI_AS collation

### Phase 4 — Power BI Dashboard
- 3-page interactive dashboard: Executive Overview, Customer Analysis,
  Transaction Analysis
- 6 DAX measures with MoM comparison
- Transaction Heatmap (Hour × Day of Week) reveals Monday 7AM peak

### Phase 5 — Advanced Analytics
- RFM Segmentation: identified 1,135 At-Risk customers generating
  highest revenue — top retention priority
- Churn Prediction: Logistic Regression with AUC = 0.946
- Top churn predictors: KYC status, customer segment, age

---

## Key Results

| Metric | Value |
|---|---|
| Total Revenue | 462 billion VND |
| MAU | ~4,800 customers/month |
| Churn Rate | 15.8% |
| Transaction Success Rate | 92% |
| At-Risk Customers | 1,135 (highest revenue group) |
| Churn Prediction AUC | 0.946 |

---

## Business Recommendations

1. **Retention priority:** 1,135 At-Risk customers generate the most
   revenue — launch targeted retention campaign immediately
2. **KYC optimization:** Push notification within 3 days of signup
   — KYC completion strongly reduces churn
3. **Geographic expansion:** Đà Nẵng and Cần Thơ have large populations
   but low penetration — growth opportunity
4. **Peak hour optimization:** Schedule maintenance on Sunday 2-4AM
   — lowest transaction volume
5. **Platinum retention:** Losing 1 Platinum customer equals losing
   8 Mass customers in revenue

---

## Technical Stack
Language:   Python 3.11
Libraries:  Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Faker
Database:   SQL Server (TANMINT) with Vietnamese_CI_AS collation
BI Tool:    Power BI Desktop
Version:    Git + GitHub
IDE:        VSCode + Jupyter Notebook + DataGrip

---

## How to Run

**1. Setup environment:**
```bash
conda create -n digital-bank python=3.11
conda activate digital-bank
pip install pandas numpy matplotlib seaborn scikit-learn faker sqlalchemy pyodbc
```

**2. Generate data:**
```bash
python data/generate_data.py
```

**3. Load to SQL Server:**
Run notebooks/phase3_sql_setup.ipynb

**4. Run analysis:**
Run notebooks/phase2_eda.ipynb

Run notebooks/phase5_rfm.ipynb

**5. Open dashboard:**
Open dashboard/digital_bank.pbix in Power BI Desktop
Refresh data connection to TANMINT
---

*Built as part of a Data Analyst portfolio targeting
fintech companies in Vietnam *