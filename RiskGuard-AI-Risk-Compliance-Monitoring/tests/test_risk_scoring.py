import pandas as pd
from src.risk_scoring import assess_risks

def test_over_limit_and_missing_receipt_raise_score():
    sample = pd.DataFrame([{
        "Employee_ID": "EMP1",
        "Expense_Category": "Travel",
        "Amount": 20000,
        "Expense_Date": pd.Timestamp("2026-01-01"),
        "Receipt_Available": "No",
        "Approval_Status": "Approved",
        "Policy_Limit": 10000,
    }])
    result = assess_risks(sample)
    assert result.loc[0, "Risk_Score"] == 45
    assert result.loc[0, "Risk_Level"] == "Medium"
