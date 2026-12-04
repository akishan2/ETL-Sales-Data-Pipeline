
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "sales_data.csv"


def extract_sales_data():
    """Read raw sales data from the CSV file."""

    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Sales data file not found: {RAW_DATA_PATH}"
        )

    sales_data = pd.read_csv(RAW_DATA_PATH)

    print("Sales data extracted successfully.")
    print(f"Total records extracted: {len(sales_data)}")

    return sales_data
