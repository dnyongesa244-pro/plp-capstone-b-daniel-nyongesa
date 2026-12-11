-- =============================================================================
-- Track B: Fintech & Mobile Money — Global Findex SQL Analysis
-- Database: findex_clean.db (tables: economies, aggregates, cleaning_log)
-- =============================================================================

-- Q1 [JOIN]: How do 2024 economy account ownership and mobile money adoption
-- compare against each economy's regional benchmark?
SELECT
    e.countrynewwb AS economy,
    e.codewb,
    e.regionwb24_hi AS region,
    e.incomegroupwb24 AS income_group,
    ROUND(e.account_t_d * 100.0, 2) AS econ_account_pct,
    ROUND(a.account_t_d * 100.0, 2) AS region_account_pct,
    ROUND((e.account_t_d - a.account_t_d) * 100.0, 2) AS diff_vs_region_pp,
    ROUND(e.mobileaccount_t_d * 100.0, 2) AS econ_mobile_acct_pct
FROM economies AS e
LEFT JOIN aggregates AS a
    ON a.countrynewwb = e.regionwb24_hi
   AND a.year = e.year
   AND a."group" = e."group"
   AND a.group2 = e.group2
WHERE e.year = 2024
  AND e."group" = 'all'
  AND e.group2 = 'all'
  AND e.account_t_d IS NOT NULL
ORDER BY econ_account_pct DESC
LIMIT 15;

-- Q2 [GROUP BY with HAVING]: Which regions have at least 15 reporting
-- economies in 2024 for mobile money ownership, and what are their average
-- mobile money, account, and digital account rates?
SELECT
    regionwb24_hi AS region,
    COUNT(*) AS reporting_economies,
    ROUND(AVG(mobileaccount_t_d) * 100.0, 2) AS avg_mobile_acct_pct,
    ROUND(AVG(account_t_d) * 100.0, 2) AS avg_account_pct,
    ROUND(AVG(dig_acc) * 100.0, 2) AS avg_digital_acct_pct
FROM economies
WHERE year = 2024
  AND "group" = 'all'
  AND group2 = 'all'
  AND mobileaccount_t_d IS NOT NULL
GROUP BY regionwb24_hi
HAVING COUNT(*) >= 15
ORDER BY avg_mobile_acct_pct DESC;

-- Q3 [Window Function — RANK & FIRST_VALUE]: How do economies rank in 2024
-- account ownership within their region, and what is the percentage-point gap
-- behind the regional leader?
SELECT
    countrynewwb AS economy,
    codewb,
    regionwb24_hi AS region,
    incomegroupwb24 AS income_group,
    ROUND(account_t_d * 100.0, 2) AS account_pct,
    RANK() OVER (
        PARTITION BY regionwb24_hi
        ORDER BY account_t_d DESC
    ) AS regional_rank,
    ROUND(
        (account_t_d - FIRST_VALUE(account_t_d) OVER (
            PARTITION BY regionwb24_hi
            ORDER BY account_t_d DESC
        )) * 100.0,
        2
    ) AS gap_vs_leader_pp
FROM economies
WHERE year = 2024
  AND "group" = 'all'
  AND group2 = 'all'
  AND account_t_d IS NOT NULL
ORDER BY region, regional_rank, economy;

-- Q4 [Window Function — LAG over Survey Waves]: Across Findex survey waves
-- (2011-2024), how does account ownership change from the prior wave for key
-- economies, highlighting growth vs. wave-to-wave decline/stagnation?
WITH wave_history AS (
    SELECT
        countrynewwb AS economy,
        codewb,
        regionwb24_hi AS region,
        year,
        account_t_d,
        LAG(year) OVER (
            PARTITION BY codewb
            ORDER BY year
        ) AS prev_year,
        LAG(account_t_d) OVER (
            PARTITION BY codewb
            ORDER BY year
        ) AS prev_account_t_d
    FROM economies
    WHERE "group" = 'all'
      AND group2 = 'all'
      AND account_t_d IS NOT NULL
)
SELECT
    economy,
    codewb,
    region,
    prev_year,
    year AS current_year,
    ROUND(prev_account_t_d * 100.0, 2) AS prev_account_pct,
    ROUND(account_t_d * 100.0, 2) AS curr_account_pct,
    ROUND((account_t_d - prev_account_t_d) * 100.0, 2) AS change_pp,
    CASE
        WHEN prev_account_t_d IS NULL THEN 'Baseline'
        WHEN account_t_d > prev_account_t_d THEN 'Growth'
        WHEN account_t_d < prev_account_t_d THEN 'Decline / Churn Risk'
        ELSE 'Flat'
    END AS wave_status
FROM wave_history
WHERE codewb IN ('KEN', 'NGA', 'ETH', 'TZA', 'UGA', 'GHA', 'ZAF', 'IND', 'BRA', 'IDN')
ORDER BY codewb, year;

-- Q5 [GROUP BY with HAVING — Demographic Segments]: In 2024, which
-- demographic subgroups (group2) are reported across at least 50 economies, and
-- what are their average account and mobile money ownership rates?
SELECT
    "group" AS segment_category,
    group2 AS subgroup,
    COUNT(*) AS economy_count,
    ROUND(AVG(account_t_d) * 100.0, 2) AS avg_account_pct,
    ROUND(AVG(mobileaccount_t_d) * 100.0, 2) AS avg_mobile_acct_pct
FROM economies
WHERE year = 2024
  AND "group" != 'all'
  AND account_t_d IS NOT NULL
GROUP BY "group", group2
HAVING COUNT(*) >= 50
ORDER BY segment_category, avg_account_pct DESC;
