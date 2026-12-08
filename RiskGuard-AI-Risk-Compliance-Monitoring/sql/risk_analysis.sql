-- 1. Claims exceeding the configured category limit
SELECT *
FROM expenses
WHERE Amount > Policy_Limit;

-- 2. Claims with missing receipts above a sample threshold
SELECT *
FROM expenses
WHERE Receipt_Available = 'No'
  AND Amount > 5000;

-- 3. Potential duplicate claim patterns
SELECT Employee_ID, Expense_Category, Amount, Expense_Date,
       COUNT(*) AS claim_count
FROM expenses
GROUP BY Employee_ID, Expense_Category, Amount, Expense_Date
HAVING COUNT(*) > 1;

-- 4. Expense totals by department
SELECT Department, SUM(Amount) AS total_claimed
FROM expenses
GROUP BY Department
ORDER BY total_claimed DESC;

-- 5. Pending approvals
SELECT *
FROM expenses
WHERE Approval_Status = 'Pending';
