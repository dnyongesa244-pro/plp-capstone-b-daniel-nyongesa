# Global Findex: Financial Inclusion & Mobile Money (2011–2024)

**Author:** Daniel Nyongesa
**Stakeholder:** VP of Growth & Product Strategy at a fintech/mobile-money provider

## Business problem and decision

Account ownership is expanding, but access does not necessarily translate into active digital use or equitable inclusion. This analysis helps a growth and product strategy team prioritize country markets and underserved segments for research, onboarding, and activation investment. Country-level survey estimates can inform prioritization; they do not establish that a specific product intervention will cause adoption.

The analysis asks:

1. How do account ownership, formal financial institution accounts, mobile money, and digital payment indicators vary across economies in the 2024 wave?
2. Which demographic groups have the largest account-ownership gaps?
3. How did account ownership change across the observed survey waves?
4. How do mobile money and digital payment patterns differ from formal financial institution account ownership?

Success is measured by a reproducible cleaning and SQLite pipeline, answered SQL questions, clearly defined 2024 KPIs, descriptive analysis and statistical tests, and decision recommendations with explicit coverage and inference limitations.

## Key findings

- The unweighted mean of country-level account-ownership estimates was **70.57%** in 2024 (141 economies), compared with **46.25%** in 2011 (144 economies). These are not population-weighted global totals.
- In 2024, the corresponding means were **32.49%** for mobile money (81 reporting economies) and **46.17%** for digital accounts/payments (98 economies). Indicator coverage differs, so these means should not be read as a matched-sample activation gap.
- Within-economy account-ownership gaps were **6.24 percentage points** by gender, **11.62 pp** by household income group, and **18.44 pp** by education group. Paired tests found these differences statistically significant; they describe country-level survey estimates, not individual-level causal effects.

## Tools

Python, pandas, NumPy, SQLite, SQL, Jupyter, Matplotlib, Seaborn, SciPy, Excel (`openpyxl`), and Looker Studio.

## Repository structure

```text
data/
  README.md                 Source, license, privacy, and download instructions
  download_data.py          Downloads the public source CSV
notebooks/
  01_cleaning.ipynb         Six-dimension audit, reusable cleaning, SQLite load
  02_eda.ipynb              Univariate, bivariate, segment, and wave analysis
  03_analysis.ipynb         SQL results, KPI scorecard, statistical tests
reports/
  executive_summary.md      Findings, recommendations, impact, limitations
  slides.pdf                Seven-slide presentation
  build_slides.py           Rebuilds the presentation PDF
  visual_report.pdf         Two-page analysis visualization
  build_visual_report.py    Rebuilds the visual report from SQLite
  stakeholder_summary.xlsx  Filterable stakeholder workbook
  build_stakeholder_summary.py Rebuilds the workbook from SQLite
chatsreport/                 Generated chart images (ignored by Git)
sql/queries.sql             Five commented analytical SQL queries
src/cleaning.py             Reusable cleaning and SQLite functions
requirements.txt            Python dependencies
```

## How to run

The public source CSV is not committed to this repository. From the repository root, download it and install the dependencies:

```bash
python data/download_data.py
python -m pip install -r requirements.txt
```

Then run the notebooks in order from the repository root:

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/01_cleaning.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/02_eda.ipynb
jupyter nbconvert --to notebook --execute --inplace notebooks/03_analysis.ipynb
```

The first notebook creates `findex_clean.db`; the later notebooks consume it. The database, source CSV, and dashboard export CSV are generated/local files and are not required to be committed. To interactively execute notebooks, open them in Jupyter and run all cells in the same order.
The EDA and analysis notebooks save each generated chart as a high-resolution PNG in `chatsreport/`; rerunning a notebook overwrites the matching image. This folder is ignored by Git.
Rebuild the stakeholder workbook, visual report, and presentation after the notebook run with `python reports/build_stakeholder_summary.py`, `python reports/build_visual_report.py`, and `python reports/build_slides.py`. The data downloader requires `curl` on `PATH`.

## Dashboard and reports

- **Live Looker Studio dashboard:** [View the dashboard](https://datastudio.google.com/reporting/d80cff74-9369-4a26-969b-3f4749eb0fa4)
- [Executive summary](reports/executive_summary.md)
- [Visual report PDF](reports/visual_report.pdf)
- [Presentation slides](reports/slides.pdf)
- [Stakeholder workbook](reports/stakeholder_summary.xlsx)

The published dashboard opens without signing in and includes an income trend, demographic and regional breakdowns, and year/region controls. **It currently shows KPI values (69.63% account ownership, 36.25% mobile money, 46.07% digital accounts/payments) that do not match the reproducible notebook/workbook results (70.57%, 32.49%, 46.17%).** Refresh its connected source/report before submission. It also has year/region dropdowns rather than the date-range/channel controls in the Duka Lab instructions; those controls do not match this Global Findex dataset.
