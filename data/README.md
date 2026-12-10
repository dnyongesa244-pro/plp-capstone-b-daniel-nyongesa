# Data Documentation — World Bank Global Findex Database (`GlobalFindexDatabase2025.csv`)

## 1. Data Source, Licence, and Access Details
* **Dataset Title:** World Bank Global Findex Database (2025 release / historical waves)
* **Source:** World Bank Open Data / Global Findex Database (`worldbank.org`)
* **Raw File:** `data/GlobalFindexDatabase2025.csv` (`8,577` rows × `438` columns; excluded from Git tracking via `.gitignore` due to CSV size/raw-data rules)
* **Coverage:** Survey years `2011, 2014, 2017, 2021, 2022, 2024` across `174` unique economy and regional/income aggregate labels (`countrynewwb` / `codewb`) and demographic breakdowns (`group` and `group2`)
* **Licence:** World Bank Open Data / Creative Commons Attribution 4.0 International (CC BY 4.0) — verify exact terms on the official World Bank Global Findex download page
* **Date Accessed:** December 2026 (update with exact download date if different)

## 2. Key Schema & Structure
* **Entity & Time Identifiers:** `countrynewwb` (economy or regional/income aggregate name), `codewb` (World Bank economy/group code), `year` (survey wave year)
* **Classification & Scale:** `regionwb24_hi` (region), `incomegroupwb24` (income group; `NaN` on regional/income aggregate rows), `pop_adult` (adult population), `group` (`all`, `gender`, `income`, `age_cat`, `urbanicity`, `laborforce`, `education`), `group2` (specific subgroup label)
* **Core Financial & Digital Inclusion Indicators (proportions `0.0` to `1.0`):** `account_t_d` (account ownership), `fiaccount_t_d` (financial institution account), `mobileaccount_t_d` (mobile money account), `dig_acc` (digital account/payments), `borrow_any_t_d` (any borrowing), plus detailed `fin*` and `con*` survey indicators

## 3. Ethics and Privacy Statement
* **Personal or Sensitive Fields:** The Global Findex dataset does **not** contain direct personal identifiers (such as names, national IDs, phone numbers, email addresses, exact street addresses, or individual respondent IDs) or individual sensitive personal data (such as health records, biometric data, or criminal history). It contains only aggregated economy-level and demographic-subgroup proportions (`group` and `group2`, such as `gender`, `income`, `age_cat`, `urbanicity`, `laborforce`, and `education`).
* **What Was Removed or Pseudonymised:** No individual-level respondent microdata are present in the source file; all rows are already aggregated at the economy/aggregate × year × demographic-group level. Any downstream analysis or SQLite exports keep only economy/group identifiers (`countrynewwb`, `codewb`, `year`, `group`, `group2`) and aggregate metrics, with no user-level or respondent-level keys introduced.
* **How Published Outputs Avoid Identifying Individuals:** All charts, tables, SQL query outputs, notebooks, Excel summaries (`reports/stakeholder_summary.xlsx`), and reports (`reports/executive_summary.md`, `reports/slides.pdf`) report strictly aggregated figures across economies, regions, income tiers, and broad demographic slices. Small-cell re-identification risk is not applicable to individual respondents because rows represent macro/subgroup survey estimates rather than individual records.
