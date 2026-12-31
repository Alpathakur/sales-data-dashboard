"""Cleans a sales table and reports what changed."""
import pandas as pd

def clean(df):
    report = {}
    before = len(df)
    df = df.drop_duplicates().copy()
    report["Duplicate rows removed"] = before - len(df)

    report["Blank regions set to Unknown"] = int(df["Region"].isna().sum())
    df["Region"] = df["Region"].fillna("Unknown").str.strip().str.title()

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for col in ["Quantity", "Price"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Don't invent sales: drop rows missing the values needed for revenue
    before = len(df)
    df = df.dropna(subset=["Date", "Quantity", "Price"])
    report["Rows dropped (missing date, quantity or price)"] = before - len(df)

    df["Revenue"] = df["Quantity"] * df["Price"]
    return df, report
