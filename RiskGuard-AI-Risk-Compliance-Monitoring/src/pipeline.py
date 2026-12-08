"""Run the end-to-end RiskGuard screening pipeline."""
from src.data_quality import load_data, quality_report
from src.risk_scoring import assess_risks
from src.anomaly_detection import add_anomaly_flags
from src.database import save_to_sqlite
from src.config import DATA_DIR

def run_pipeline():
    df = load_data()
    report = quality_report(df)
    assessed = assess_risks(df)
    assessed = add_anomaly_flags(assessed)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output_path = DATA_DIR / "risk_assessment_results.csv"
    assessed.to_csv(output_path, index=False)
    db_path = save_to_sqlite(assessed)
    return assessed, report, output_path, db_path

if __name__ == "__main__":
    results, report, output, database = run_pipeline()
    print("Data quality:", report)
    print(f"Assessment saved: {output}")
    print(f"SQLite database saved: {database}")
    print(results["Risk_Level"].value_counts())
