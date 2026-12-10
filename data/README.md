## 1. Data Source & Licence

* **Source:** World Bank Global Findex Database (`GlobalFindexDatabase2025.csv`), covering survey waves 2011, 2014, 2017, 2021, 2022, 2024 across 174 economy and regional/income aggregate labels (162 economies with `incomegroupwb24` populated and 12 regional/income aggregates without `incomegroupwb24`) over 8,577 rows and 438 columns.
* **Licence:** World Bank Open Data / Creative Commons Attribution 4.0 International (CC BY 4.0) (confirm exact release licence terms on the official World Bank Global Findex page when publishing).
* **Access & Storage:** Downloaded from World Bank (`worldbank.org`); raw CSV is stored locally under `data/GlobalFindexDatabase2025.csv` and excluded from Git tracking via `.gitignore` (`*.csv`, `*.db`).

## 2. Grain of Each Table & Fields Used

* **Source / Raw Table (`findex_raw` from `GlobalFindexDatabase2025.csv`):**

  * **Grain:** One row per economy or regional/income aggregate (`countrynewwb`, `codewb`) × survey year (2011, 2014, 2017, 2021, 2022, 2024) × demographic dimension (`group`) × demographic subgroup (`group2`) (0 duplicate rows on `(countrynewwb, codewb, year, group, group2)`).

* **Clean Analytical Tables (loaded into SQLite / produced by `src/cleaning.py` and `01_cleaning.ipynb`):**

  * **`economies_clean`** (Economy-level rows where `incomegroupwb24` is non-null): One row per economy (`countrynewwb`, `codewb`) × `year` × `group` × `group2`.
  * **`aggregates_clean`** (Regional & income-group benchmark rows where `incomegroupwb24` is null): One row per regional/income aggregate (`countrynewwb`, `codewb`) × `year` × `group` × `group2`.

* **Fields Used:**

  * **Identifiers & Strata:** `countrynewwb`, `codewb`, `year`, `regionwb24_hi`, `incomegroupwb24`, `pop_adult`, `group` (`all`, `gender`, `income`, `age_cat`, `urbanicity`, `laborforce`, `education`), `group2` (`all`, `men`, `women`, `richest 60%`, `poorest 40%`, `age 25+`, `ages 15-24`, `rural`, `urban`, `out of laborforce`, `in laborforce`, `secondary edu or more`, `prim edu or less`).
  * **Core Adoption & Usage Indicators (proportions 0.0–1.0):** `account_t_d` (8,487 non-null), `fiaccount_t_d` (8,395 non-null), `mobileaccount_t_d` (2,527 non-null), `borrow_any_t_d` (6,412 non-null), `fin4_d` (1,123 non-null), and `dig_acc` (1,375 non-null), alongside relevant `fin*` / `con*` payment and account indicators explored in `02_eda.ipynb`.

## 3. Ethics and Privacy Statement (Section 3.23)

* **Personal or Sensitive Fields:** The raw Global Findex table contains no direct personal identifiers (such as names, national IDs, phone numbers, email addresses, street addresses, or individual respondent IDs) and no individual-level sensitive personal data (such as health status, biometrics, or criminal records). All values are population-weighted survey estimates/proportions grouped by economy, wave year, and broad demographic slices (`gender`, `income`, `age_cat`, `urbanicity`, `laborforce`, `education`).
* **What Was Removed or Pseudonymised:** Because the dataset is already published in aggregated tabular form rather than respondent microdata, no individual respondent rows or PII columns needed to be stripped from raw microdata. In our cleaning pipeline (`src/cleaning.py`) and downstream SQLite/Excel/report outputs, we retain only economy/aggregate codes (`codewb`, `countrynewwb`), survey wave (`year`), demographic slice labels (`group`, `group2`), and aggregate metrics—never introducing respondent-level keys or exporting any raw/unverified individual records.
* **Why Published Outputs Cannot Identify Individuals:** Every chart, SQL query output, KPI table, workbook (`reports/stakeholder_summary.xlsx`), and narrative report (`reports/executive_summary.md` / `.pdf`, `reports/slides.pdf`) presents macro-level country/regional figures or broad demographic subgroup averages across survey waves. Because no individual-level observations exist in the dataset and reporting is restricted to economy and group aggregates, no individual respondent can be re-identified from published outputs.