"""Load analysed records into a local SQLite database."""
import sqlite3
from src.config import DB_PATH

def save_to_sqlite(df, db_path=DB_PATH):
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as connection:
        df.to_sql("expenses", connection, if_exists="replace", index=False)
    return db_path
