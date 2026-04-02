"""
pipeline/transform.py
─────────────────────
Stage 3 — Data Transformation

Aggregates clean row-level data into three summary tables:
  • monthly   — revenue, units, transactions per month
  • by_product — revenue, units per product
  • by_region  — revenue, units per region
"""

import pandas as pd
from typing import Tuple


MONTH_ORDER = ["Jan 2024", "Feb 2024", "Mar 2024", "Apr 2024"]


def transform_data(
    df: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Aggregate clean DataFrame into summary tables.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned DataFrame from clean_data().

    Returns
    -------
    monthly    : pd.DataFrame  — grouped by month
    by_product : pd.DataFrame  — grouped by product
    by_region  : pd.DataFrame  — grouped by region
    """

    # ── Monthly summary ───────────────────────────────────────
    monthly = (
        df.groupby("month")
          .agg(
              revenue=("total",    "sum"),
              units=  ("quantity", "sum"),
              transactions=("total", "count"),
          )
          .reset_index()
    )
    monthly["month"] = pd.Categorical(
        monthly["month"], categories=MONTH_ORDER, ordered=True
    )
    monthly = monthly.sort_values("month").reset_index(drop=True)
    monthly["revenue"] = monthly["revenue"].round(2)

    # ── By product ────────────────────────────────────────────
    by_product = (
        df.groupby("product")
          .agg(revenue=("total", "sum"), units=("quantity", "sum"))
          .reset_index()
          .rename(columns={"product": "name"})
    )
    by_product["revenue"] = by_product["revenue"].round(2)

    # ── By region ─────────────────────────────────────────────
    by_region = (
        df.groupby("region")
          .agg(revenue=("total", "sum"), units=("quantity", "sum"))
          .reset_index()
          .rename(columns={"region": "name"})
    )
    by_region["revenue"] = by_region["revenue"].round(2)

    return monthly, by_product, by_region
