"""Load the cleaned frame into SQLite for reproducible SQL analysis."""
from pathlib import Path
import sqlite3

def create_database(df, db_path='data/processed/global_superstore.db'):
    path=Path(db_path); path.parent.mkdir(parents=True,exist_ok=True)
    with sqlite3.connect(path) as con:
        df.to_sql('transactions',con,if_exists='replace',index=False)
        con.execute('CREATE INDEX IF NOT EXISTS idx_transactions_order ON transactions("Order ID")')
        con.execute('CREATE INDEX IF NOT EXISTS idx_transactions_year ON transactions(Year)')
    return path
