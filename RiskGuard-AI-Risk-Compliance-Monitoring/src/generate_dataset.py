"""Generate a fictional, synthetic employee expense dataset."""
import csv
import random
from datetime import datetime, timedelta
from src.config import CSV_PATH

random.seed(42)

DEPARTMENTS = ["IT", "HR", "Finance", "Sales", "Marketing"]
POLICY_LIMITS = {
    "Travel": 15000,
    "Food": 3000,
    "Accommodation": 10000,
    "Transport": 2000,
    "Office Supplies": 5000,
}
PAYMENT_METHODS = ["Credit Card", "Debit Card", "Cash"]
STATUSES = ["Pending", "Approved", "Rejected"]

def generate_records(original_count=500, duplicate_count=12):
    records = []
    categories = list(POLICY_LIMITS)
    for i in range(1, original_count + 1):
        category = random.choice(categories)
        date = datetime(2026, 1, 1) + timedelta(days=random.randint(0, 330))
        records.append({
            "Expense_ID": f"EXP{i:04d}",
            "Employee_ID": f"EMP{random.randint(101, 150)}",
            "Department": random.choice(DEPARTMENTS),
            "Expense_Category": category,
            "Amount": random.randint(500, 20000),
            "Expense_Date": date.strftime("%Y-%m-%d"),
            "Receipt_Available": random.choices(["Yes", "No"], weights=[90, 10])[0],
            "Approval_Status": random.choice(STATUSES),
            "Payment_Method": random.choice(PAYMENT_METHODS),
            "Policy_Limit": POLICY_LIMITS[category],
        })

    # Add duplicate-like claims with different Expense_ID values.
    for i in range(duplicate_count):
        duplicate = random.choice(records).copy()
        duplicate["Expense_ID"] = f"EXP{original_count + i + 1:04d}"
        records.append(duplicate)
    return records

def main():
    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    records = generate_records()
    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    print(f"Created {len(records)} synthetic expense records at {CSV_PATH}")

if __name__ == "__main__":
    main()
