import os
import logging
import pandas as pd

from sqlalchemy import create_engine, text


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


DB_USER = os.environ["DB_USER"]
DB_PASSWORD = os.environ["DB_PASSWORD"]
DB_NAME = os.environ["DB_NAME"]

HOSTS = ["ephemeral-db", "persistent-db"]


def ingest_data():

    df = pd.read_csv("/data/sales.csv")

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

    records = df.to_dict("records")

    for host in HOSTS:

        engine = create_engine(
            f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{host}:5432/{DB_NAME}"
        )

        try:
            with engine.begin() as connection:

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

                # Insert the row, or update it if product_id already exists
                connection.execute(text("""
                    INSERT INTO sales (date, product_id, product, quantity, unit_price, sales)
                    VALUES (:date, :product_id, :product, :quantity, :unit_price, :sales)
                    ON CONFLICT (product_id) DO UPDATE SET
                        date       = EXCLUDED.date,
                        product    = EXCLUDED.product,
                        quantity   = EXCLUDED.quantity,
                        unit_price = EXCLUDED.unit_price,
                        sales      = EXCLUDED.sales;
                """), records)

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