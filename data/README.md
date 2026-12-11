# Data source, preparation, and privacy

## Source, license, and access

- **Dataset:** World Bank, *Global Findex Database 2025*, country-level CSV (`GlobalFindexDatabase2025.csv`), covering the 2011, 2014, 2017, 2021, and 2024 survey waves. The supplied source file also contains 2022 observations.
- **Official download page:** <https://www.worldbank.org/en/publication/globalfindex/download-data>
- **Direct CSV download:** <https://thedocs.worldbank.org/en/doc/be6615202d1f08a25855c8ac2d615122-0050012025/related/GlobalFindexDatabase2025.csv>
- **License:** World Bank open data is made available under the [Creative Commons Attribution 4.0 International license](https://creativecommons.org/licenses/by/4.0/). Attribute the World Bank and Global Findex Database when reusing the data; review the linked source page and license terms when redistributing.
- **Date accessed:** 11 December 2026.
- **Local file:** `data/GlobalFindexDatabase2025.csv` (downloaded by `python data/download_data.py`). The raw CSV is not tracked by Git; the download script uses the official direct URL. The dataset is below 50 MB.
- The downloader requires `curl` on `PATH` to follow the World Bank's download redirect.

The source file used for this analysis contains **8,577 rows and 438 columns**. After cleaning, the SQLite database contains 7,893 economy rows and 684 regional/income aggregate rows across years and demographic categories. Counts refer to records, not unique respondents.

## Grain and fields

- **Source rows:** One economy or regional/income aggregate × survey year × demographic dimension (`group`) × subgroup (`group2`). The expected key is `(countrynewwb, codewb, year, group, group2)`.
- **`economies` table:** Rows whose `incomegroupwb24` is populated, at the same economy/year/group/subgroup grain.
- **`aggregates` table:** Rows whose `incomegroupwb24` is null, at the same aggregate/year/group/subgroup grain.
- **`cleaning_log` table:** One record per cleaning operation, with its quality dimension, row count, and action.

Analysis fields include economy/aggregate labels and codes (`countrynewwb`, `codewb`), year, region and income group, adult population (`pop_adult`), demographic strata (`group`, `group2`), and adoption/usage indicators such as `account_t_d`, `fiaccount_t_d`, `mobileaccount_t_d`, `dig_acc`, `borrow_any_t_d`, and `fin4_d`. Indicator fields are proportions when populated; the cleaning function adds percentage helper columns for the core indicators.

## Ethics and Privacy Statement (Section 3.23)

The downloaded country-level file is an aggregated survey dataset, not respondent microdata. It contains no names, contact details, national identifiers, respondent IDs, or direct individual records. It does contain broad demographic categories such as gender, household-income group, age, urban/rural residence, labor-force status, and education. These are sensitive in context even though they are not attached to identifiable respondents.

No respondent-level personal fields were removed or pseudonymised because none are present in this country-level extract. The cleaning and analysis retain published economy/group labels and aggregate estimates only; they do not join to other data or create person-level keys. Published charts, SQL outputs, and the workbook report country-level or broad-subgroup averages, not respondent records. This substantially limits direct identification risk, but aggregate data cannot guarantee zero inference risk for every small population. Outputs should not be used to infer attributes about named individuals or small local communities.
