import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Read database settings from .env
load_dotenv()

host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_NAME")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")

# Create database connection
connection_string = (
    f"postgresql+psycopg2://{user}:{password}"
    f"@{host}:{port}/{database}"
)

engine = create_engine(connection_string)

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database();")
        )
        print("Connected successfully!")
        print("Database:", result.scalar())

except Exception as error:
    print("Connection failed!")
    print(error)
