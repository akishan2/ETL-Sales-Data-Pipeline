
import sqlite3
from pathlib import Path
import pandas as pd

DATABASE_PATH = Path(__file__).resolve().parent / "data" / "sales.db"

connection = sqlite3.connect(DATABASE_PATH)

sales_data = pd.read_sql_query(
    "SELECT * FROM sales",
    connection
)

print("\nDATABASE VERIFICATION")
print(sales_data.to_string(index=False))

print("\nTotal records in database:", len(sales_data))

connection.close()
