from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
DB_PATH = DATA_DIR / "riskguard.db"
CSV_PATH = DATA_DIR / "expense_data.csv"
