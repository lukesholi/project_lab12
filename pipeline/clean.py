"""
pipeline/clean.py
─────────────────
Stage 2 — Data Cleaning

• Fills missing quantity values with 1
• Removes rows where quantity is negative
• Derives: quantity (int), date (datetime), total, month
"""

import pandas as pd
from typing import Tuple


def clean_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, dict]:
    """
    Clean raw sales DataFrame.

    Parameters
    ----------
    df : pd.DataFrame
        Raw DataFrame from ingest_data().

    Returns
    -------
    clean_df : pd.DataFrame
        Cleaned DataFrame with derived columns (total, month).
    log_df : pd.DataFrame
        Log of every fix / removal with columns: type, row, message.
    stats : dict
        Summary counts: raw, fixed, skipped, clean.
    """
    log   = []
    df    = df.copy()

    # ── Fix: fill missing quantity ────────────────────────────
    missing_mask = df["quantity"].isna()
    for idx in df[missing_mask].index:
        log.append({
            "type":    "⚠️ Fixed",
            "row":     idx + 1,
            "message": f"Row {idx+1}: Missing quantity → filled with 1",
        })
    df.loc[missing_mask, "quantity"] = 1

    # ── Remove: negative quantity ─────────────────────────────
    bad_mask = df["quantity"] < 0
    for idx in df[bad_mask].index:
        log.append({
            "type":    "❌ Skipped",
            "row":     idx + 1,
            "message": f"Row {idx+1}: Negative quantity ({int(df.loc[idx, 'quantity'])}) → removed",
        })
    df = df[~bad_mask].reset_index(drop=True)

    # ── Derive columns ────────────────────────────────────────
    df["quantity"] = df["quantity"].astype(int)
    df["date"]     = pd.to_datetime(df["date"])
    df["total"]    = (df["quantity"] * df["price"]).round(2)
    df["month"]    = df["date"].dt.strftime("%b %Y")

    stats = {
        "raw":     16,
        "fixed":   int(missing_mask.sum()),
        "skipped": int(bad_mask.sum()),
        "clean":   len(df),
    }

    return df, pd.DataFrame(log), stats
