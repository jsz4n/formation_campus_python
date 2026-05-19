import sqlite3
import pandas as pd


def load_clients(db_path: str) -> pd.DataFrame:
    """Connect to SQLite database and load the clients table.

    Args:
        db_path: Path to the SQLite database file.

    Returns:
        DataFrame containing all rows from the clients table.
    """
    conn = sqlite3.connect(db_path)
    try:
        df = pd.read_sql("SELECT * FROM clients", conn)
    finally:
        conn.close()
    return df
