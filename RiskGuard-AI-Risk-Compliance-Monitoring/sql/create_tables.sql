CREATE TABLE IF NOT EXISTS expenses (
    Expense_ID TEXT PRIMARY KEY,
    Employee_ID TEXT,
    Department TEXT,
    Expense_Category TEXT,
    Amount REAL,
    Expense_Date TEXT,
    Receipt_Available TEXT,
    Approval_Status TEXT,
    Payment_Method TEXT,
    Policy_Limit REAL
);
