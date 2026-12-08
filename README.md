# 🛡️ RiskGuard – AI-Powered Risk & Compliance Monitoring

**RiskGuard** is a Python-based application that analyzes employee expense claims, identifies potential policy violations, detects unusual transactions, and helps finance teams review risky expenses.

### 🚀 Key Features
- Detects potential duplicate expense claims.
- Identifies missing receipts and expenses exceeding policy limits.
- Assigns Low, Medium, and High risk scores.
- Uses Machine Learning (Isolation Forest) to detect unusual patterns.
- Stores and analyzes data using SQL.
- Provides AI-assisted explanations for flagged claims.
- Displays insights through an interactive Streamlit dashboard.

### 🛠️ Tech Stack
Python | Pandas | NumPy | SQL | SQLite | Scikit-learn | Streamlit

### ⚙️ Run Locally

```bash
git clone https://github.com/JerushaOlive24/RiskGuard-AI-Risk-Compliance-Monitoring.git
cd RiskGuard-AI-Risk-Compliance-Monitoring
python -m venv .venv
```

Activate the environment (Windows):

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate data and run the pipeline:

```bash
python -m src.generate_dataset
python -m src.pipeline
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

### 🎯 Objective
To demonstrate how Python, SQL, Machine Learning, and AI can support expense risk identification, compliance monitoring, and data-driven decision-making.

### 🔐 Disclaimer
This project uses synthetic data and illustrative risk rules. Risk flags indicate potential concerns and require human review.

### 👩‍💻 Author
**Jerusha Olive**

[GitHub Profile](https://github.com/JerushaOlive24)

## Project Demo

[Watch RiskGuard Demo](https://youtu.be/lxxYtx7-rs0)
