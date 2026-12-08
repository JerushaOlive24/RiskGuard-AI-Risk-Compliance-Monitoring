"""Load and validate the expense dataset."""
import pandas as pd
from src.config import CSV_PATH

REQUIRED_COLUMNS = [
    "Expense_ID", "Employee_ID", "Department", "Expense_Category",
    "Amount", "Expense_Date", "Receipt_Available", "Approval_Status",
    "Payment_Method", "Policy_Limit",
]

def load_data(path=CSV_PATH):
    df = pd.read_csv(path)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    df["Expense_Date"] = pd.to_datetime(df["Expense_Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Policy_Limit"] = pd.to_numeric(df["Policy_Limit"], errors="coerce")
    return df

def quality_report(df):
    return {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_expense_ids": int(df["Expense_ID"].duplicated().sum()),
        "invalid_amounts": int((df["Amount"].isna() | (df["Amount"] <= 0)).sum()),
        "invalid_dates": int(df["Expense_Date"].isna().sum()),
    }

if __name__ == "__main__":
    data = load_data()
    print(quality_report(data))
