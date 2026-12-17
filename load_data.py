"""
main script to load data and display records.
"""

import pandas as pd
from app_model.db import connect_db
from app_model.users import register_user, login_user
from app_model.records import load_data, get_all_records

if __name__ == "__main__":
    conn = connect_db()

    df = get_all_records(conn)

    print(df.head())
