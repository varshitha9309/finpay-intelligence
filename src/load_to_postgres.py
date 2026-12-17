import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()

# Database configuration
connection_string = (
    f"postgresql+psycopg2://"
    f"{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}"
    f"/{os.getenv('DB_NAME')}"
)

engine = create_engine(connection_string)

# Read prepared dataset
file_path = "data/processed/finpay_business_transactions.csv"
df = pd.read_csv(file_path)

print("Dataset loaded:", df.shape)

# Import into PostgreSQL
df.to_sql(
    name="transactions",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=10000,
    method="multi"
)

print("Successfully imported transactions into PostgreSQL!")

# Verify imported records
with engine.connect() as connection:
    count = connection.exec_driver_sql(
        "SELECT COUNT(*) FROM transactions"
    ).scalar()

    print("Records in PostgreSQL:", count)

engine.dispose()
