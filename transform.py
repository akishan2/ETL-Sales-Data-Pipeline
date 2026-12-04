
import pandas as pd


def transform_sales_data(sales_data):
    """Clean and transform raw sales data."""

    initial_count = len(sales_data)

    # Remove duplicate orders
    sales_data = sales_data.drop_duplicates(
        subset=["order_id"]
    ).copy()

    # Remove extra spaces from text columns
    text_columns = [
        "customer_name",
        "product",
        "category",
        "region"
    ]

    for column in text_columns:
        sales_data[column] = sales_data[column].astype("string").str.strip()

    # Convert columns to numeric values
    numeric_columns = [
        "quantity",
        "unit_price",
        "discount"
    ]

    for column in numeric_columns:
        sales_data[column] = pd.to_numeric(
            sales_data[column],
            errors="coerce"
        )

    # Convert order dates
    sales_data["order_date"] = pd.to_datetime(
        sales_data["order_date"],
        errors="coerce"
    )

    # Remove records with missing or invalid required values
    required_columns = [
        "order_id",
        "order_date",
        "customer_name",
        "product",
        "category",
        "region",
        "quantity",
        "unit_price",
        "discount"
    ]

    sales_data = sales_data.dropna(
        subset=required_columns
    ).copy()

    # Remove invalid numerical values
    sales_data = sales_data[
        (sales_data["quantity"] > 0) &
        (sales_data["unit_price"] >= 0) &
        (sales_data["discount"].between(0, 1))
    ].copy()

    # Calculate sales revenue after discount
    sales_data["total_sales"] = (
        sales_data["quantity"] *
        sales_data["unit_price"] *
        (1 - sales_data["discount"])
    )

    # Reset row numbering
    sales_data = sales_data.reset_index(drop=True)

    print("Sales data transformation completed.")
    print(f"Original records: {initial_count}")
    print(f"Clean records: {len(sales_data)}")
    print(f"Removed records: {initial_count - len(sales_data)}")

    return sales_data
