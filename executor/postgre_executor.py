import psycopg2
import pandas as pd
from config.db_config import POSTGRES_CONFIG

def execute_postgres(query):

    conn = psycopg2.connect(**POSTGRES_CONFIG)

    df = pd.read_sql(query, conn)

    conn.close()

    return df