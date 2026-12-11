# Global Financial Inclusion & Mobile Money Adoption (2011–2024)

**PLP Data Analytics Capstone — Track B (Fintech & Mobile Money)**  
**Author:** Daniel Nyongesa  
**Live Interactive Dashboard:** [View Looker Studio Dashboard](https://datastudio.google.com/reporting/d80cff74-9369-4a26-969b-3f4749eb0fa4)

---

## 1. Project Overview & Business Question

Financial inclusion is a foundational driver of economic resilience, household savings, and small-business growth. Over the past decade, mobile money and digital payment rails have transformed access to financial services across emerging markets—particularly in Sub-Saharan Africa.

**Core Analytical Question:**  
> *How have account ownership, digital payments, and mobile money adoption evolved globally between 2011 and 2024 across income tiers, regions, and demographic subgroups—and where do the largest last-mile inclusion gaps remain?*

---

## 2. Interactive Dashboard & Key Deliverables

* **Live Looker Studio Dashboard:** [https://datastudio.google.com/reporting/d80cff74-9369-4a26-969b-3f4749eb0fa4](https://datastudio.google.com/reporting/d80cff74-9369-4a26-969b-3f4749eb0fa4)
* **Executive Summary:** [`reports/executive_summary.md`](reports/executive_summary.md)
* **Stakeholder Excel Workbook:** [`reports/stakeholder_summary.xlsx`](reports/stakeholder_summary.xlsx) *(Multi-tab KPI summary, regional adoption, longitudinal income trends, and demographic equity gaps with embedded charts)*
* **Visual Dashboard PDF Export:** [`reports/visual_report.pdf`](reports/visual_report.pdf)

---

## 3. Data Source & Methodology

* **Dataset:** World Bank Global Findex Database (`2011`, `2014`, `2017`, `2021`, `2022`, `2024`) covering **$N = 7{,}803$** economy-segment-wave records across **141+ reporting economies**.
* **Pipeline Architecture:**
  1. **Data Audit & Cleaning (`Python` / `pandas`):** Standardized economy codes (`codewb`), survey wave years, demographic segmentation (`segment_type`, `segment_value`), and percentage indicator scaling (`0–100`).
  2. **Relational Storage & Querying (`SQLite` / `SQL`):** Loaded cleaned tables into a local SQLite database (`findex.db`) and executed window-function, cohort, and cross-regional aggregation queries.
  3. **Exploratory & Statistical Analysis (`Python`):** Quantified multi-wave growth trajectories, active digital usage conversion gaps, and within-economy demographic disparities.
  4. **BI Visualization & Stakeholder Reporting (`Looker Studio` & `Excel`):** Built a two-page interactive dashboard featuring `2024` cross-economy KPI scorecards, multi-wave income trend lines, regional mobile money rankings, and demographic inclusion bar charts.

---

## 4. Headline Findings (2011–2024)

| Metric / Dimension | Key Benchmark | Insight |
| :--- | :---: | :--- |
| **2024 Avg. Account Ownership** | **70.57%** | Up ~20 percentage points since 2011 across reporting economies (`segment_type = all`). |
| **2024 Avg. Digital Account Usage** | **46.17%** | Reveals a **24.4 pp activation gap** between owning an account and actively transacting digitally. |
| **2024 Avg. Mobile Money Adoption** | **32.49%** | Driven by rapid mobile-first leapfrogging across developing markets. |
| **Top Mobile Money Region** | **38.8%** | **Sub-Saharan Africa (excluding high income)** leads all global regions in mobile money penetration. |
| **Education Inclusion Gap** | **18.3 pp** | Secondary education or more (**69.4%**) vs. primary education or less (**51.1%**). |
| **Income Quintile Gap** | **12.4 pp** | Richest 60% of households (**67.2%**) vs. poorest 40% (**54.8%**). |
| **Gender & Geography Gaps** | **6.4 pp / 7.0 pp** | Men (**65.1%**) outpace women (**58.7%**); urban adults (**74.9%**) outpace rural adults (**67.9%**). |

---

## 5. Repository Structure

```text
plp-capstone-b-daniel-nyongesa/
├── data/
│   ├── raw/                        # Original World Bank Global Findex CSV files
│   └── processed/                  # Cleaned & dashboard-ready dataset (findex_dashboard_data.csv)
├── notebooks/
│   ├── 01_data_cleaning.ipynb      # Schema standardization, missing-value audit & scaling
│   ├── 02_eda.ipynb                # Exploratory analysis & demographic gap profiling
│   └── 03_analysis.ipynb           # Multi-wave trend modeling & stakeholder table exports
├── sql/
│   └── findex_queries.sql          # SQLite analytical queries (KPIs, regional & equity views)
├── reports/
│   ├── executive_summary.md        # One-to-two-page strategic summary & recommendations
│   ├── stakeholder_summary.xlsx    # Multi-tab formatted Excel workbook with embedded charts
│   └── visual_report.pdf           # Exported PDF of the Looker Studio dashboard
└── README.md                       # Project documentation & live dashboard link
```

---

## 6. How to Reproduce

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/plp-capstone-b-daniel-nyongesa.git
   cd plp-capstone-b-daniel-nyongesa
   ```
2. **Install Python dependencies:**
   ```bash
   pip install pandas numpy openpyxl matplotlib seaborn jupyter
   ```
3. **Run the notebooks in order** (`01_data_cleaning.ipynb` → `02_eda.ipynb` → `03_analysis.ipynb`) to regenerate `findex_dashboard_data.csv` and the summary outputs in `reports/`.
4. **Explore the live dashboard** via the [Looker Studio report link](https://datastudio.google.com/reporting/d80cff74-9369-4a26-969b-3f4749eb0fa4) using the `year` and `region` filter controls.