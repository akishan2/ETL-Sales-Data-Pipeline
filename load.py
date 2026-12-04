
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "sales.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH}"


def load_sales_data(sales_data):
    """Load cleaned sales data into SQLite."""

    engine = create_engine(DATABASE_URL)

    try:
        sales_data.to_sql(
            name="sales",
            con=engine,
            if_exists="replace",
            index=False
        )

        print("Sales data loaded successfully.")
        print(f"Records loaded: {len(sales_data)}")
        print(f"Database location: {DATABASE_PATH}")

    finally:
        engine.dispose()
