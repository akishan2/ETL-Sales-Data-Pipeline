
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "data" / "sales.db"


def run_sales_analysis():
    """Generate sales reports using SQL queries."""

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    print("\n========== SALES ANALYSIS ==========\n")

    # 1. Total revenue
    cursor.execute("""
        SELECT SUM(total_sales)
        FROM sales
    """)
    total_revenue = cursor.fetchone()[0]
    print(f"Total Revenue: Rs. {total_revenue:,.2f}")

    # 2. Highest revenue product
    cursor.execute("""
        SELECT product, SUM(total_sales) AS revenue
        FROM sales
        GROUP BY product
        ORDER BY revenue DESC
        LIMIT 1
    """)
    product = cursor.fetchone()
    print(f"Top Product: {product[0]} (Rs. {product[1]:,.2f})")

    # 3. Best performing region
    cursor.execute("""
        SELECT region, SUM(total_sales) AS revenue
        FROM sales
        GROUP BY region
        ORDER BY revenue DESC
        LIMIT 1
    """)
    region = cursor.fetchone()
    print(f"Top Region: {region[0]} (Rs. {region[1]:,.2f})")

    # 4. Average order value
    cursor.execute("""
        SELECT AVG(total_sales)
        FROM sales
    """)
    average_order = cursor.fetchone()[0]
    print(f"Average Order Value: Rs. {average_order:,.2f}")

    # 5. Total number of orders
    cursor.execute("""
        SELECT COUNT(DISTINCT order_id)
        FROM sales
    """)
    total_orders = cursor.fetchone()[0]
    print(f"Total Orders: {total_orders}")

    connection.close()

    print("\n========== ANALYSIS COMPLETED ==========\n")


if __name__ == "__main__":
    run_sales_analysis()
