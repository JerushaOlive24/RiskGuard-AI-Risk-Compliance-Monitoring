"""Transparent, configurable rules-based expense risk assessment."""
import pandas as pd

def assess_risks(df):
    result = df.copy()
    result["Potential_Duplicate"] = result.duplicated(
        subset=["Employee_ID", "Expense_Category", "Amount", "Expense_Date"],
        keep=False
    )
    result["Missing_Receipt_Flag"] = result["Receipt_Available"].eq("No")
    result["Over_Policy_Flag"] = result["Amount"] > result["Policy_Limit"]
    result["Missing_Approval_Flag"] = result["Approval_Status"].eq("Pending")

    # Illustrative weights for this learning project, not an industry standard.
    result["Risk_Score"] = (
        result["Potential_Duplicate"].astype(int) * 30
        + result["Missing_Receipt_Flag"].astype(int) * 20
        + result["Over_Policy_Flag"].astype(int) * 25
        + result["Missing_Approval_Flag"].astype(int) * 10
    ).clip(upper=100)

    result["Risk_Level"] = pd.cut(
        result["Risk_Score"],
        bins=[-1, 29, 59, 100],
        labels=["Low", "Medium", "High"]
    ).astype(str)
    return result
