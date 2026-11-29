import os
import pandas as pd
from sqlalchemy import create_engine

# Database settings
DB_USER = os.environ["DB_USER"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_NAME = os.environ["DB_NAME"]

HOSTS = ["ephemeral-db", "persistent-db"]

# Read CSV file
df = pd.read_csv("/data/sales.csv")

# Connect and load data into both databases
for host in HOSTS:

    engine = create_engine(
        f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{host}:5432/{DB_NAME}"
    )

    df.to_sql("sales", engine, if_exists="replace", index=False)

    print(f"Loaded {len(df)} rows into {host}")