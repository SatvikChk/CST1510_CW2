from pathlib import Path
import pandas as pd

PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"

def load_data(conn):
    """Load data from a CSV file into the SQLite database."""
    df = pd.read_csv(PATH)
    df.to_sql("records", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into the database.")

def get_all_records(conn):
    """Retrieve all records from the database."""
    df = pd.read_sql("SELECT * FROM records", conn)
    return df
