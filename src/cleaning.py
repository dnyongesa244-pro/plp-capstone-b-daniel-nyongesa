from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

GRAIN_COLS: List[str] = ["countrynewwb", "codewb", "year", "group", "group2"]
STRING_COLS: List[str] = [
    "countrynewwb",
    "codewb",
    "regionwb24_hi",
    "incomegroupwb24",
    "group",
    "group2",
]
CORE_INDICATOR_COLS: List[str] = [
    "account_t_d",
    "fiaccount_t_d",
    "mobileaccount_t_d",
    "borrow_any_t_d",
    "fin4_d",
    "dig_acc",
]


def clean_findex_data(
    df: pd.DataFrame,
    clip_proportions: bool = False,
) -> Tuple[Dict[str, pd.DataFrame], pd.DataFrame]:
    """Clean Global Findex data and return (cleaned_tables, cleaning_log).

    Parameters
    ----------
    df : pd.DataFrame
        Raw Global Findex dataframe.
    clip_proportions : bool, default False
        If True, clips proportion indicators outside [0.0, 1.0] to [0.0, 1.0];
        if False, flags or keeps values in [0.0, 1.0] and logs findings.

    Returns
    -------
    tuple[dict[str, pd.DataFrame], pd.DataFrame]
        Dictionary with keys ``"economies"`` and ``"aggregates"``, plus a
        structured ``cleaning_log`` DataFrame.
    """
    log_entries: List[Dict[str, object]] = []
    work = df.copy()
    initial_rows = len(work)

    # 1. Standardize string columns (trim whitespace)
    trimmed_cells = 0
    for col in STRING_COLS:
        if col in work.columns:
            non_null_mask = work[col].notna()
            as_str = work.loc[non_null_mask, col].astype(str)
            stripped = as_str.str.strip()
            changed = int((as_str != stripped).sum())
            trimmed_cells += changed
            work.loc[non_null_mask, col] = stripped
    log_entries.append({
        "step": "trim_string_whitespace",
        "dimension": "Validity / Consistency",
        "rows_affected": trimmed_cells,
        "action": f"Trimmed leading/trailing whitespace across {trimmed_cells} string cells.",
    })

    # 2. Enforce numeric types on year, pop_adult, and indicator columns
    if "year" in work.columns:
        work["year"] = pd.to_numeric(work["year"], errors="coerce").astype("Int64")
    if "pop_adult" in work.columns:
        work["pop_adult"] = pd.to_numeric(work["pop_adult"], errors="coerce")

    present_indicators = [c for c in CORE_INDICATOR_COLS if c in work.columns]
    for col in present_indicators:
        work[col] = pd.to_numeric(work[col], errors="coerce")

    # Identify proportion-like columns (all *_d or non-missing within [0, 1])
    prop_cols = [
        c for c in work.columns
        if c not in {"year", "pop_adult"} and c not in STRING_COLS
        and pd.api.types.is_numeric_dtype(work[c])
    ]
    out_of_bounds_count = 0
    for col in prop_cols:
        series = work[col].dropna()
        oob_mask = (series < 0.0) | (series > 1.0)
        n_oob = int(oob_mask.sum())
        out_of_bounds_count += n_oob
        if clip_proportions and n_oob > 0:
            work[col] = work[col].clip(lower=0.0, upper=1.0)

    log_entries.append({
        "step": "validate_numeric_and_proportions",
        "dimension": "Validity",
        "rows_affected": out_of_bounds_count,
        "action": (
            f"Cast year/pop_adult/indicators to numeric; found {out_of_bounds_count} "
            f"out-of-[0, 1] values across {len(prop_cols)} numeric indicator columns "
            f"(clip_proportions={clip_proportions})."
        ),
    })

    # 3. Remove exact duplicate rows and deduplicate on grain if needed
    exact_dups = int(work.duplicated().sum())
    if exact_dups > 0:
        work = work.drop_duplicates().reset_index(drop=True)

    available_grain = [c for c in GRAIN_COLS if c in work.columns]
    grain_dups = int(work.duplicated(subset=available_grain).sum()) if available_grain else 0
    if grain_dups > 0:
        work = work.drop_duplicates(subset=available_grain, keep="first").reset_index(drop=True)

    log_entries.append({
        "step": "deduplicate_rows",
        "dimension": "Uniqueness",
        "rows_affected": exact_dups + grain_dups,
        "action": (
            f"Removed {exact_dups} exact duplicate rows and {grain_dups} grain duplicates "
            f"on {available_grain}."
        ),
    })

    # 4. Split economies (incomegroupwb24 present) vs regional/income aggregates
    has_income_group = work["incomegroupwb24"].notna() if "incomegroupwb24" in work.columns else pd.Series(True, index=work.index)
    economies_df = work[has_income_group].copy().reset_index(drop=True)
    aggregates_df = work[~has_income_group].copy().reset_index(drop=True)

    log_entries.append({
        "step": "split_economies_and_aggregates",
        "dimension": "Consistency",
        "rows_affected": len(aggregates_df),
        "action": (
            f"Separated {len(economies_df):,} economy rows (incomegroupwb24 non-null) "
            f"from {len(aggregates_df):,} regional/income aggregate rows (incomegroupwb24 null) "
            f"out of {initial_rows:,} total rows."
        ),
    })

    # 5. Add derived percentage helper columns on core indicators for readability
    for frame in (economies_df, aggregates_df):
        for col in present_indicators:
            pct_col = f"{col}_pct"
            frame[pct_col] = (frame[col] * 100.0).round(2)

    log_entries.append({
        "step": "add_percentage_columns",
        "dimension": "Completeness / Usability",
        "rows_affected": len(economies_df) + len(aggregates_df),
        "action": f"Added rounded percentage (*_pct) columns for {present_indicators}.",
    })

    cleaning_log = pd.DataFrame(log_entries)
    clean_tables: Dict[str, pd.DataFrame] = {
        "economies": economies_df,
        "aggregates": aggregates_df,
    }
    return clean_tables, cleaning_log


def load_clean_tables_to_sqlite(
    clean_tables: Dict[str, pd.DataFrame],
    cleaning_log: pd.DataFrame,
    db_path: str | Path = "findex_clean.db",
) -> None:
    """Load cleaned tables and cleaning log into a SQLite database."""
    db_file = Path(db_path)
    db_file.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_file) as conn:
        for table_name, table_df in clean_tables.items():
            table_df.to_sql(table_name, conn, if_exists="replace", index=False)
        cleaning_log.to_sql("cleaning_log", conn, if_exists="replace", index=False)
