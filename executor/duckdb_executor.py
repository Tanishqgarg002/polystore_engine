import duckdb
import pandas as pd
from config.db_config import DUCKDB_FILE

def execute_duckdb(query):

    conn = duckdb.connect(DUCKDB_FILE)

    df = conn.execute(query).fetchdf()

    conn.close()

    return df