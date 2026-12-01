
import os
import logging
import pandas as pd

from sqlalchemy import create_engine, text


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Database settings
DB_USER = os.environ["DB_USER"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_NAME = os.environ["DB_NAME"]

HOSTS = ["ephemeral-db", "persistent-db"]


def ingest_data():

    df = pd.read_csv("/data/sales.csv")

    # Standardise column names
    df.columns = [
        "date",
        "product_id",
        "product",
        "quantity",
        "unit_price",
        "sales"
    ]

    df["date"] = pd.to_datetime(df["date"]).dt.date

    logger.info("Read %s records from CSV", len(df))

    for host in HOSTS:

        engine = create_engine(
            f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{host}:5432/{DB_NAME}"
        )

        try:
            with engine.begin() as connection:

                # Create table
                connection.execute(text("""
                    CREATE TABLE IF NOT EXISTS sales (
                        date DATE,
                        product_id VARCHAR(20) PRIMARY KEY,
                        product VARCHAR(100),
                        quantity INTEGER,
                        unit_price NUMERIC(12, 2),
                        sales NUMERIC(12, 2)
                    );
                """))

                logger.info("Sales table created or already exists in %s", host)

                # Clear previous records before refreshing
                connection.execute(text("DELETE FROM sales"))

                # Load current CSV records
                df.to_sql(
                    "sales",
                    connection,
                    if_exists="append",
                    index=False
                )

            logger.info("Successfully loaded %s records into %s", len(df), host)

        except Exception:
            logger.exception("Ingestion failed for %s", host)
            raise

        finally:
            engine.dispose()


if __name__ == "__main__":
    logger.info("RetailFlow ingestion started")
    ingest_data()
    logger.info("RetailFlow ingestion completed")
