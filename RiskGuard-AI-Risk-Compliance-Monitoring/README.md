# RiskGuard – AI-Assisted Expense Risk & Compliance Monitoring

A beginner-friendly portfolio project demonstrating how Python, SQL, basic machine learning and optional Generative AI can support initial expense-risk screening.

> **Important:** This is an educational demonstration using synthetic data. Risk flags are not proof of fraud or misconduct and must be reviewed by a human.

## Business problem
Finance teams may need to review large volumes of employee expense claims. RiskGuard demonstrates a simple workflow to identify potential duplicate patterns, missing receipts, claims above configured limits and pending approvals.

## Features
- Synthetic expense dataset generator.
- Data quality checks and validation.
- Transparent, configurable rule-based risk scoring.
- Isolation Forest anomaly detection.
- SQLite database output.
- SQL examples for common review queries.
- Streamlit dashboard with filters and KPIs.
- Optional GenAI explanation assistant (works with a safe local fallback when no API key is configured).
- AI governance and risk documentation.

## Technology
Python, Pandas, SQLite, SQL, Scikit-learn, Streamlit, optional OpenAI API, Git and GitHub.

## Project structure
```text
data/             Synthetic CSV and generated outputs
src/              Data generation, validation, risk scoring, ML and pipeline
sql/              SQL schema and analysis queries
dashboard/        Streamlit dashboard
documentation/    Business process, risk methodology and AI governance
tests/            Basic automated tests
```

## Setup (Windows / VS Code)
1. Install Python 3.10 or later.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Generate the synthetic dataset:

```bash
python -m src.generate_dataset
```

6. Run the analysis pipeline:

```bash
python -m src.pipeline
```

7. Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

8. Run tests:

```bash
pytest
```

## Optional GenAI setup
Copy `.env.example` to `.env`, add your own API key and optionally set the model name. Keep `.env` private and never commit it. Without an API key, the app uses a local rule-based explanation fallback.

Only send synthetic or properly authorised, minimised data to an external AI provider.

## Risk methodology
The sample scoring weights and thresholds are illustrative. See [risk_methodology.md](documentation/risk_methodology.md). They are not regulatory standards or PwC-approved controls.

## AI governance
See [AI_Governance_and_Risk_Assessment.md](documentation/AI_Governance_and_Risk_Assessment.md) for privacy, human oversight, model limitations, bias, monitoring and access-control considerations.

## Limitations
- Synthetic data does not represent real company expense behaviour.
- The ML model is an unsupervised anomaly-screening demonstration, not a fraud classifier.
- The model uses only amount and policy limit.
- No claim should be rejected solely based on a RiskGuard score.
- Production deployment would require approved policies, security review, validation, monitoring and audit controls.

## Future enhancements
- Add role-based reviewer workflow and audit logs.
- Add configurable policy rules by region and employee grade.
- Evaluate model behaviour on a labelled, authorised dataset.
- Add reviewer feedback and model monitoring.
- Add Power BI integration and richer reporting.

## Author
Add your name, LinkedIn and GitHub profile here.
