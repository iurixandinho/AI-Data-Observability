"""Optional SQLite persistence for synthetic observations."""
import sqlite3
from contextlib import closing

def save(frame, path):
    with closing(sqlite3.connect(path)) as conn:
        with conn:
            frame.to_sql('demo_observations', conn, if_exists='replace', index=False)

def load(path):
    import pandas as pd
    with closing(sqlite3.connect(path)) as conn:
        return pd.read_sql_query('SELECT * FROM demo_observations', conn)
