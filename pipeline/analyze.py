"""
pipeline/analyze.py
───────────────────
Stage 4 — Analysis & KPI Computation

Computes seven key performance indicators from the
transformed summary tables.
"""

import pandas as pd


def analyze_data(
    monthly:    pd.DataFrame,
    by_product: pd.DataFrame,
    by_region:  pd.DataFrame,
) -> dict:
    """
    Compute KPIs from transformed tables.

    Parameters
    ----------
    monthly    : pd.DataFrame  — from transform_data()
    by_product : pd.DataFrame  — from transform_data()
    by_region  : pd.DataFrame  — from transform_data()

    Returns
    -------
    dict with keys:
        Total Revenue, Total Units Sold, Total Transactions,
        Avg Order Value, Best Month, Best Product, Best Region
    """
    total_revenue = monthly["revenue"].sum()
    total_units   = monthly["units"].sum()
    total_tx      = monthly["transactions"].sum()
    avg_order     = total_revenue / total_tx if total_tx else 0

    best_month   = monthly.loc[monthly["revenue"].idxmax(),   "month"]
    best_product = by_product.loc[by_product["revenue"].idxmax(), "name"]
    best_region  = by_region.loc[by_region["revenue"].idxmax(),  "name"]

    return {
        "Total Revenue":      f"${total_revenue:,.2f}",
        "Total Units Sold":   int(total_units),
        "Total Transactions": int(total_tx),
        "Avg Order Value":    f"${avg_order:,.2f}",
        "Best Month":         str(best_month),
        "Best Product":       best_product,
        "Best Region":        best_region,
    }
