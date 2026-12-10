# Global Findex Digital Payment & Mobile Money Expansion Analysis (2011–2024)

**Repository:** `plp-capstone-b-daniel-nyongesa`\
**Author:** Daniel Nyongesa

---

## 1. Stakeholder

* **Primary Stakeholder:** VP of Growth & Product Strategy (Fintech & Mobile Money Expansion)
* **Secondary Stakeholders:** Market Expansion / Partnerships Lead, Risk & Compliance Lead, and Analytics Engineering

---

## 2. Business Question

How do digital-payment and mobile-money adoption patterns, demographic inclusion gaps, and multi-wave longitudinal trajectories across economies and segments in the World Bank Global Findex database (2011–2024) identify high-value expansion markets, underserved user segments, and sustained adoption versus churn/stagnation risks?

---

## 3. Decision It Informs

Where to prioritize market entry, onboarding/activation campaigns, and product retention interventions—specifically deciding which economies and demographic segments (such as women, poorest 40%, ages 15–24, rural, and primary education or less) warrant focused mobile-money/digital-payment investment versus where adoption is already mature or stalling between survey waves.

---

## 4. Specific Analytical Questions

1. **Active Usage & Digital Adoption Drivers:**\
   How do overall account ownership (`account_t_d`), mobile money ownership (`mobileaccount_t_d`), financial institution accounts (`fiaccount_t_d`), and digital payment usage (`dig_acc`) vary across regions, income groups (`incomegroupwb24`), and demographic slices (`group` / `group2`) in the latest survey wave (2024)?

2. **High-Value Markets & Segments:**\
   Which economies (filtering out regional/income aggregates where `incomegroupwb24` is missing) and demographic segments combine high adult population scale (`pop_adult`) with strong mobile-money or digital-payment adoption—and how does Kenya (`KEN`) compare against regional and income-group peers?

3. **Churn, Stagnation & Wave-over-Wave Retention:**\
   Across Findex waves (2011, 2014, 2017, 2021, 2022, 2024), how do economy- and segment-level adoption trajectories evolve, and where are adoption declines or plateaus ("churn"/stagnation) concentrated when accounting for incomplete or missing survey waves?

4. **Demographic Inclusion Gaps:**\
   How wide are adoption gaps across gender (men vs. women), income (richest 60% vs. poorest 40%), age (age 25+ vs. ages 15–24), urbanicity (urban vs. rural), and education (secondary education or more vs. primary education or less), and are those gaps statistically significant across key cohorts?

---

## 5. How Success Will Be Measured

* **Reproducibility & Pipeline Integrity:**\
  Cloning `plp-capstone-b-daniel-nyongesa` and running `src/cleaning.py` and `notebooks/01_cleaning.ipynb` through `03_analysis.ipynb` executes end-to-end without errors, logs all cleaning steps and six-dimension data-quality checks, populates the SQLite database cleanly, and reproduces every table, SQL result, statistical test, and chart.

* **Deliverable Completeness:**\
  Every required file (`README.md`, `data/README.md`, `src/cleaning.py`, `notebooks/01_cleaning.ipynb`, `notebooks/02_eda.ipynb`, `notebooks/03_analysis.ipynb`, `sql/queries.sql`, `reports/executive_summary.md` or `.pdf`, `reports/visual_report.pdf` or `dashboard.png` with live link in `README.md`, `reports/slides.pdf` up to 10 slides, `reports/stakeholder_summary.xlsx`, and `requirements.txt`) is present at its exact path and meets the rubric.

* **Decision Utility:**\
  Findings translate directly into concrete market/segment prioritization and retention recommendations backed by quantified adoption rates, wave-to-wave shifts, statistical tests, and explicit data limitations (such as aggregate country/group survey rows rather than individual user transaction logs).

---

## 6. Repository Structure

```text
plp-capstone-b-daniel-nyongesa/
├── data/
│   └── README.md                  # Data dictionary, source details, and schema notes
├── notebooks/
│   ├── 01_cleaning.ipynb          # Data ingestion, quality checks, and SQLite load
│   ├── 02_eda.ipynb               # Exploratory data analysis across waves and regions
│   └── 03_analysis.ipynb          # Hypothesis testing, cohort gaps, and Kenya benchmarking
├── reports/
│   ├── executive_summary.md       # Concise strategic brief for stakeholders (or .pdf)
│   ├── visual_report.pdf          # Static visual report (or dashboard.png + live link)
│   ├── slides.pdf                 # Executive presentation deck (max 10 slides)
│   └── stakeholder_summary.xlsx   # Formatted summary tables and KPI metrics
├── sql/
│   └── queries.sql                # Analytical SQL queries against the SQLite database
├── src/
│   └── cleaning.py                # Modular data cleaning and validation pipeline
├── requirements.txt               # Python dependencies
└── README.md                      # Project overview and setup instructions
```

---

## 7. Quickstart & Reproduction Instructions

1. **Clone the repository:**

   ```bash
   git clone https://github.com/<your-username>/plp-capstone-b-daniel-nyongesa.git
   cd plp-capstone-b-daniel-nyongesa
   ```

2. **Create a virtual environment and install dependencies:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Run the cleaning pipeline & notebooks:**

   ```bash
   python src/cleaning.py
   jupyter nbconvert --to notebook --execute --inplace notebooks/01_cleaning.ipynb
   jupyter nbconvert --to notebook --execute --inplace notebooks/02_eda.ipynb
   jupyter nbconvert --to notebook --execute --inplace notebooks/03_analysis.ipynb
   ```

---

## 8. Interactive Dashboard & Reports

* **Live Dashboard Link:** `[Add Live Dashboard URL Here]`
* **Executive Summary:** `reports/executive_summary.md`
* **Slide Deck:** `reports/slides.pdf`
* **Stakeholder Workbook:** `reports/stakeholder_summary.xlsx`